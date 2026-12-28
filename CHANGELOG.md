# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.16.1] - 2026-12-28

### Fixed

- Include tests in source distributions ([#162](https://github.com/lesscpy/lesscpy/pull/162))

## [0.16.0] - 2026-12-17

### Changed

- Remove obsolete source distribution manifest and setuptools configuration ([#148](https://github.com/lesscpy/lesscpy/pull/148)).
- Run Dependabot checks daily ([#145](https://github.com/lesscpy/lesscpy/pull/145)).

### Fixed

- Allow plain word suffixes on parent selectors ([#156](https://github.com/lesscpy/lesscpy/pull/156)).
- Prevent captured variables from overwriting mixin arguments ([#155](https://github.com/lesscpy/lesscpy/pull/155)).
- Recognize the `::marker` pseudo-element ([#154](https://github.com/lesscpy/lesscpy/pull/154)).
- Preserve block comment text in escaped Less strings ([#153](https://github.com/lesscpy/lesscpy/pull/153)).
- Preserve mixed-unit arithmetic and Less unit inheritance in CSS `calc()` expressions ([#158](https://github.com/lesscpy/lesscpy/pull/158)).
- Report the package version in the compiler CLI ([#152](https://github.com/lesscpy/lesscpy/pull/152)).
- Preserve whitespace after universal selectors ([#151](https://github.com/lesscpy/lesscpy/pull/151)).
- Correct the build status badge in the README ([#147](https://github.com/lesscpy/lesscpy/pull/147)).
- Correct version-check output in the publishing workflow ([#146](https://github.com/lesscpy/lesscpy/pull/146)).