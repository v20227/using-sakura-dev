# Defensive review

- Identify the authorized surface and the data that must remain private. Trace boundaries through input handling, file paths, permission checks, storage, logs, inter-process messages and external calls.
- Check intended access with safe local fixtures. Protect user data, avoid external probing and redact secrets. Inspect shipped artifacts and public examples separately from the working directory.
- Confirm both allowed and denied behavior. For permission or storage changes include a prior-version fixture and recovery. Apply the ordinary review evidence levels. A skipped check stays open.
