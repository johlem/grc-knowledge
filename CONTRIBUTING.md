# Contributing

Thanks for helping improve grc-knowledge. Corrections are especially welcome: a wrong article number, an outdated deadline, a missing source.

## How
1. Open an issue or a pull request.
2. For any claim someone would act on (deadline, threshold, article, authority), give the **official source** and, if possible, the exact article or paragraph. Claims, corrections and cross-links are edited in [`data/`](data/) (format: [`data/SCHEMA.md`](data/SCHEMA.md)), not in `VERIFICATION.md`, which is generated.
3. Run `python3 scripts/grc.py build` and `python3 scripts/grc.py check` before opening the pull request. If you add or replace a PDF in `texts/`, run `python3 scripts/grc.py extract` first. To report a wrong claim, use the issue form *Report a wrong or outdated claim*.
4. Sign off each commit (`git commit -s`), which adds a `Signed-off-by:` line (Developer Certificate of Origin, https://developercertificate.org).

## Licence of contributions (please read)

By submitting a contribution, you certify that you have the right to submit it, and you agree that:

1. **Your contribution is published under the licence of the part of the repository it belongs to:** Apache License 2.0 for code (program files), CC BY-SA 4.0 for notes and data (Markdown, CSV, JSON and other content).
2. **Additional grant to the maintainer:** you grant Johnny Lemarquis (JOHLEM) a worldwide, royalty-free, non-exclusive, perpetual and irrevocable licence to use, reproduce, modify, distribute and sublicense your contribution under other terms as well, including commercial terms.
3. **You keep the copyright** in your contribution. Nothing is assigned.

**Commitment from the maintainer:** the public version of grc-knowledge will always stay available under an open-source licence. The additional grant exists so the project can be reused in other works of the maintainer (for example CyberRamen) and relicensed if ever needed, not to close the public version.

Don't contribute material you don't have the right to share (for example ISO standard text, or confidential documents from an employer or client).
