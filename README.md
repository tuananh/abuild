# abuild

Experimenting with Dagger to hopefully make the mundane tasks of an Alpine package maintainer easier.

## abump

This will do `abump`, then `abuild` to test it and finally export the `APKBUILD` file to current working dir

```sh
dagger call abump --src . --package-name "rustical" --version "0.9.8" --repo "testing" export --path=./APKBUILD
```