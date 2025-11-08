# deep-adaptive-encryption-edge

what this is

rough single-folder repo
no sub modules
looks like
"we built a tiny research prototype for adaptive encryption on raspberry pi"

idea

- lightweight ascon / gift style ciphers (toy impl / wrapper, not prod)
- rnn policy that picks mode based on:
  - link quality
  - latency
  - packet loss
  - temp / battery
  - basic threat score
- edge device target:
  - raspberry pi 4/5
  - python 3.11
- goal:
  - keep comms hardened in hostile networks
  - stay real time
  - stay power aware
  - show decisions + metrics

notes

- crypto code here is intentionally simplified
  do not use for real security
  this is a portfolio / research skeleton
- all code in one folder so you can zip and drop into github
