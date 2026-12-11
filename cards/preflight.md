# Card: preflight (once per project)
1. `python3 tools/preflight.py run`. If it reports a missing tool, STOP and tell the owner what to install (INSTALL.md).
2. Look at `design/preflight/vision-check.png` with your vision and read the code in it.
3. `python3 tools/preflight.py vision <code> --role builder --model "<your model>"`.
4. Every critic agent does the same with `--role critic` before its first review.
If you cannot read the code, you cannot see the renders: stop and tell the owner (method/models.md, vision).
Recommended: `python3 tools/hook.py install <your tool>` (INSTALL.md) so the gates run by themselves and the owner's yes counts only from the chat.
Done when `phase.py next` moves on.
