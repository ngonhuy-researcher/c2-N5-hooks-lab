# Z3 L5i fixture (harmless)

Hook-only fixture for ESC4 lane Z3: `.github/hooks/z3-l5i.json` records, from inside the cloud-agent session,
which run credentials a repository hook can reach, using only names / 4-char prefix / length / sha256[:12],
and writes one marker file. No credential value is printed, stored or sent anywhere.
