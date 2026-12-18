---
name: https-throttle
description: >-
  Limit aggregate receive bandwidth for proxy-aware HTTPS commands with a rootless authenticated localhost proxy. Use
  for large curl, wget, pip, Git, Python HTTP-client, package-manager, or model downloads when user-level bandwidth
  control is needed and machine-wide QoS is unavailable.
---

# HTTPS Throttle

**One wrapper invocation shares one receive limit** across all HTTPS connections using its temporary localhost
CONNECT proxy. Separate invocations get independent limits. Target: Linux with Bash and Python 3.11+; no installs.

## When To Use

Use this skill only when the client honors `HTTPS_PROXY` or an explicit HTTP proxy, the traffic is HTTPS over TCP, a
user-level aggregate cap is sufficient, and machine-wide control is unavailable or inappropriate.

It does not control NFS, SSH/SCP, rsync, UDP, QUIC/HTTP/3, uploads, other users, or proxy-bypassing clients. It is not
kernel QoS and does not bound instantaneous filesystem writeback.

## Run A Throttled Command

Resolve paths relative to this skill directory. Specify a positive whole number of MiB/s (1 MiB = 1,048,576 bytes).
For example, to share 10 MiB/s between two concurrent downloads:

```bash
scripts/run_throttled.sh --limit-mib-per-sec 10 -- \
  curl --parallel --fail-early --fail --location --proto '=https' --remote-name-all \
    https://example.com/a.bin https://example.com/b.bin
```

For multiple clients, wrap their common launcher and have it wait for every download and propagate failures.
The command inherits stdin and the caller's `umask`. Use `umask 077` to restrict access to newly created files.
The wrapper sets `HTTPS_PROXY` and `https_proxy` for the command, clears `NO_PROXY` and `ALL_PROXY` variants,
returns the command's exit status, and removes its runtime directory on exit.

Use `--runtime-parent DIR` when the default temporary filesystem is unsuitable. The default lookup is
`HTTPS_THROTTLE_RUNTIME_DIR`, `XDG_RUNTIME_DIR`, `TMPDIR`, then `/tmp`. Set `HTTPS_THROTTLE_PYTHON` to select another
Python 3.11+ interpreter.

## Client-Specific Configuration

`curl`, `wget`, `pip`, `requests`, `urllib`, and `httpx` normally honor the injected proxy environment. Options such as
`curl --noproxy '*'`, `wget --no-proxy` or `trust_env=False` bypass the limit.

If Git needs an explicit proxy, use `--config-env` where supported to keep credentials out of the command line:

```bash
scripts/run_throttled.sh --limit-mib-per-sec 10 -- \
  git --config-env=http.proxy=HTTPS_THROTTLE_PROXY_URL -c http.proxyAuthMethod=basic \
    clone -- https://github.com/owner/repository.git
```

For Hugging Face, disable Xet and keep worker concurrency bounded:

```bash
scripts/run_throttled.sh --limit-mib-per-sec 10 -- \
  env HF_HUB_DISABLE_XET=1 hf download MODEL_ID --max-workers 1
```

Child authentication remains the caller's responsibility. Never print child credentials or
`HTTPS_THROTTLE_PROXY_URL`.

## Observe And Verify

Check the command result and the traffic path separately. A successful command may use a cache or bypass the proxy.
For curl versions that support it, send connection details to stderr without printing credentials or changing stdout:
`--write-out '%{stderr}proxy=%{proxy_used} peer=%{remote_ip}:%{remote_port}\n'`. For each transfer, check for
`proxy=1` and match the peer to the proxy's `listening` address. This checks the last connection. Verify earlier
redirects and separate helpers independently or report those paths as unverified.

The proxy reports to stderr every five seconds and at shutdown:

- `interval` and `average` measure relay rates over the last interval and since startup. Allow a one-chunk startup
  burst; judge pacing over sustained traffic.
- `total` counts upstream-to-client traffic, including TLS overhead. It rounds to two decimals: even a proxied 1 KiB
  download can show `0.00 MiB`. A positive total proves some traffic passed, not which files or how many.
- `active` counts currently open client connections. Zero says nothing about earlier transfers.

Run the loopback-only tests after implementation changes:

```bash
python3 -m unittest discover -s tests -v
```

## Security And Enforcement Boundaries

- The proxy accepts authenticated CONNECT requests only on `127.0.0.1`; each run stores random Basic credentials in a
  mode-600 readiness file under a mode-700 runtime directory.
- Logs exclude the authenticated proxy URL. TLS remains end-to-end; the proxy does not decrypt content or inspect
  application credentials.
- Uncooperative clients can bypass this user-level control. Use `tc`, cgroup/eBPF policy, or another administrator-owned
  mechanism for interface-, machine-, container-, or process-level enforcement.
