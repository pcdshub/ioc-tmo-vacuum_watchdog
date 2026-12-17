# TMO Vacuum Watchdog Python IOC
Scripts for running TMO vacuum watchdog. This is a "Python IOC" in the sense that the script can be started from iocmanager, but there are no heartbeat or status PVs associated with it. To actually start and stop the watcher process, use the controls on the TMO beamline vacuum screen, not iocmanager. The IOC should always be running in iocmanager.

## TODO after starting a repo with this template:

- [x] Update the primary group in CODEOWNERS to be a code owners team that you are a part of
- [x] Review the pull request template: update, adapt, replace as needed
- [x] Update the .gitignore to be relevant to your project. See https://github.com/github/gitignore for helpful resources.
- [x] Add any relevant project-specific checks to .pre-commit-config.yaml
- [x] Edit this README to be about your project, not about the template
