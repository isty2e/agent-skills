# LikeC4 DSL Reference

LikeC4 merges top-level blocks across project `.c4`/`.likec4` files: `specification` defines kinds, `model` declares
elements and relationships, `views` shows structure or interactions, and `deployment` describes where elements run.

## Three-File Example

Suppose attempt A of job J times out. Can its late completion still finish J? The overview identifies who decides,
the state view shows which attempt counts, and the sequence contrasts two completions for the same job. Names and
rules are illustrative.

`architecture/specification.c4`:

```likec4
specification {
  element system
  element worker
  element stateStore
  element entity
}
```

`architecture/model/jobs.c4`:

```likec4
model {
  jobs = system 'Job Service' {
    recovery = worker 'Recovery Worker' {
      description 'Recovery.onTimeout launches a replacement only after the store accepts it.'
    }
    executor = worker 'Executor' {
      description 'Executor.run reports the job and attempt it ran, even after a timeout.'
    }
    store = stateStore 'Job Store' {
      description '''
        Sole writer. JobStore.replace and JobStore.complete each check and update atomically:
        only the current, running attempt can be replaced or completed.
      '''
    }

    job = entity 'Job' {
      description '''
        jobId: JobId survives retries. currentAttemptId: AttemptId selects the attempt
        whose state determines the job outcome.
      '''
    }
    attempt = entity 'Attempt' {
      description '''
        attemptId: AttemptId is unique within jobId: JobId.
        state starts at Running and can end at Superseded or Succeeded.
      '''
    }

    recovery -> store 'Replace a timed-out attempt by (jobId, attemptId)'
    recovery -> executor 'Start the new (jobId, attemptId)'
    executor -> store 'Complete by (jobId, attemptId)'
    store -> job 'Switch currentAttemptId on replacement'
    store -> attempt 'Supersede and create together, or mark succeeded'
    job -> attempt 'One or more attempts per job; exactly one current'
  }
}
```

`architecture/views/jobs.c4`:

```likec4
views {
  view jobs-overview of jobs {
    title 'Who runs and commits retries?'
    include jobs.recovery, jobs.executor, jobs.store
  }

  view job-state of jobs {
    title 'Which attempt determines the job outcome?'
    include jobs.store, jobs.job, jobs.attempt
  }

  dynamic view completion-after-retry {
    title 'A finishes after B replaces it'
    variant sequence
    jobs.recovery -> jobs.store 'Replace A for job J'
    jobs.recovery <- jobs.store 'A superseded; B running and current'
    jobs.recovery -> jobs.executor 'Run B for J'
    jobs.executor -> jobs.store 'Complete (J, A) late'
    jobs.executor <- jobs.store 'Reject: B is current'
    jobs.executor -> jobs.store 'Complete (J, B)'
    jobs.executor <- jobs.store 'Accept: B succeeded, so J succeeded'
  }
}
```

Use qualified nested IDs such as `jobs.store` across files. Sequence participants must have no children. Dynamic steps
can show interactions without corresponding static relationships; declare a model relationship when recording a standing
dependency.

Check the other order too: if A succeeds before the timeout request reaches the store, A is still current but no longer
running. The store refuses the replacement, so the recovery worker never starts B. Both the guard and its owner matter.

Official syntax: [specification](https://likec4.dev/dsl/specification/), [model](https://likec4.dev/dsl/model/),
[view predicates](https://likec4.dev/dsl/views/predicates/), [dynamic views](https://likec4.dev/dsl/views/dynamic/), and
[model diffs](https://likec4.dev/dsl/diff/). Adapted from the
[official DSL skill](https://github.com/likec4/likec4/tree/2339a2bdf00ab0054ad3c9ac22cc4d09236cd21b/skills/likec4-dsl).
