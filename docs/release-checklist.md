# Release Checklist / 发布检查清单

Use this before tagging a public release.

发布公开版本前使用这份清单。

## Required / 必做

- [ ] `VERSION` is updated.
- [ ] `CHANGELOG.md` has a matching version entry.
- [ ] `project.json` has the same version.
- [ ] `pets/two-and-a-half-year-trainee/VERSION` has the same version.
- [ ] `pets/two-and-a-half-year-trainee/pet.json` keeps the stable pet id.
- [ ] `spritesheet.webp` validates as `1536 x 1872` WEBP RGBA.
- [ ] Preview GIFs in `assets/` match the current spritesheet.
- [ ] README links render correctly on GitHub.
- [ ] `scripts/check-project.py` passes before and after packaging.
- [ ] `dist/checksums.txt` is generated for the release archive.
- [ ] No generated prompts, decoded frames, source screenshots, video frames, or private paths are included.
- [ ] No real-person names, agency names, watermarks, or endorsement claims are included.

## Commands / 命令

```bash
./scripts/validate-local.sh
./scripts/check-project.sh
./scripts/package-release.sh
./scripts/check-project.sh
```

The release ZIP and `checksums.txt` will be written to `dist/`.

发布 ZIP 和 `checksums.txt` 会输出到 `dist/`。
