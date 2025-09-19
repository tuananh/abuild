import dagger
from dagger import dag, function, object_type


@object_type
class Abuild:
    @function
    def abump(
        self,
        src: dagger.Directory,
        package_name: str,
        version: str,
        repo: str = "main",
    ) -> dagger.Container:
        """
        Bump an Alpine Linux package and build it.
        """
        valid_repos = ["main", "community", "testing"]
        if repo not in valid_repos:
            raise ValueError(
                f"Invalid repository '{repo}'. Valid repos are: {', '.join(valid_repos)}"
            )

        container = (
            dag.container()
            .from_("registry.alpinelinux.org/alpine/docker-abuild:edge-x86_64")
            .with_exec(["git", "config", "--global", "user.email", "abuild@alpinelinux.org"])
            .with_exec(["git", "config", "--global", "user.name", "abuild"])
            .with_directory("/ro_workspace", src)
            .with_exec(["cp", "-r", "/ro_workspace", "/tmp/workspace"])
            .with_workdir(f"/tmp/workspace/{repo}/{package_name}")
            .with_exec(["abuild-keygen", "-ani"])
            .with_exec(["abump", f"{package_name}-{version}"])
            .with_exec(["abuild", "-r"])
        )

        return container.file(f"/tmp/workspace/{repo}/{package_name}/APKBUILD")
