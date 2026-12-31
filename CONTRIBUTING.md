# Contributing

Thanks for checking the code. The most useful contribution is a reproduction.

1. Run `python tools/verify.py` and compare with [VERIFY.md](VERIFY.md).
2. If an engine prints something different from `expected/`, open an issue with your Python version, your numpy and scipy versions, the command, and the full output. Please don't edit `expected/` to make a mismatch go away. The reference output is what the reels showed.
3. The engines are kept as they were run for the reels. Fixes to bugs or open seams the engines themselves flag are welcome as discussion, but a change to an engine's numbers should be proposed separately, not folded in silently.

By contributing, you agree that your contribution is licensed under the Apache License 2.0.
