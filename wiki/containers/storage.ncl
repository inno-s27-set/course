let r = import "../registry.ncl" in
{
  id = "TOPIC:containers/storage",

  concepts = {
    container_writable_layer = {
      id = "CONCEPT@TOPIC:containers/storage//container_writable_layer",
      key = "container_writable_layer",
      kind = "concept",
      course_term = true,
      title = "Container writable layer",
      definition = m%"
        The writable layer stores changes a container makes to its own filesystem outside mounted paths.
        Each container has its own layer, even when two containers use the same image.
      "%,
      examples = [
        {
          body = m%"
        Mount a volume at `/backup` and write a file to an unmounted `/data` directory.
        Removing the container deletes that file even if you keep the volume.
      "%
        }
      ],
      related = [r.concepts."containers/storage".named_volume.id],
    },
    named_volume = {
      id = "CONCEPT@TOPIC:containers/storage//named_volume",
      key = "named_volume",
      kind = "concept",
      course_term = true,
      title = "Named volume",
      definition = m%"
        A named volume is storage Docker manages under a name on a Docker host.
        The volume name identifies the storage and the mount destination identifies where the container sees it.
      "%,
      examples = [
        {
          body = m%"
        In Compose, `records:/data` mounts the volume named `records` at `/data`.
        A replacement can mount `scratch` at the same destination.
        Compare the actual volume names on the Docker host.
      "%
        }
      ],
    },
    bind_mount = {
      id = "CONCEPT@TOPIC:containers/storage//bind_mount",
      key = "bind_mount",
      kind = "concept",
      course_term = true,
      title = "Bind mount",
      definition = "A bind mount makes a specific host file or directory accessible at a path inside a container.",
      examples = [
        {
          body = m%"
        In Compose, `./records:/data` mounts a host directory.
        Compare the source with `records:/data`.
        Both use the same destination.
        Check the mount type and resolved source.
        A different host directory can make retained files appear to vanish.
      "%
        }
      ],
      related = [r.concepts."containers/storage".named_volume.id],
    },
  },

  principles = {
    restart_preserves_writable_layer = {
      id = "PRIN@TOPIC:containers/storage//restart_preserves_writable_layer",
      key = "restart_preserves_writable_layer",
      kind = "principle",
      course_term = true,
      title = "A container keeps its writable layer across restarts",
      definition = m%"
        Stopping and starting the same container preserves its writable layer.
        Removing the container discards that layer.
      "%,
      examples = [
        {
          body = m%"
        Write a file outside any mount.
        If the application leaves it alone, the file survives a restart.
        A new container from the same image has its own layer and lacks that file.
        Compare container IDs to check whether a replacement occurred.
      "%
        }
      ],
      related = [r.concepts."containers/storage".container_writable_layer.id],
    },
    replacement_reuses_mounted_data = {
      id = "PRIN@TOPIC:containers/storage//replacement_reuses_mounted_data",
      key = "replacement_reuses_mounted_data",
      kind = "principle",
      course_term = true,
      title = "A replacement can reuse mounted data",
      definition = "A replacement container can read previously saved files if it mounts the same retained named volume or host directory and has permission to read them.",
      examples = [
        {
          body = m%"
        Save a vote in a database that stores its files in a volume at `/data`.
        Compare the mount source and destination before and after replacement.
        Reuse the same volume at `/data` and the vote remains visible.
        Mount an empty volume there and the original volume still holds the vote, but the database can no longer see it.
      "%
        }
      ],
      related = [r.concepts."containers/storage".named_volume.id, r.concepts."containers/storage".bind_mount.id],
    },
  },

  tools = {
    docker = {
      id = "TOOL@TOPIC:containers/storage//docker",
      key = "docker",
      kind = "tool",
      course_term = true,
      title = "Docker",
      definition = m%"
        Docker builds images and runs applications in containers.
        An image packages the application and its dependencies, and a container is an instance of that image.
      "%,
    },
    docker_compose = {
      id = "TOOL@TOPIC:containers/storage//docker_compose",
      key = "docker_compose",
      kind = "tool",
      course_term = true,
      title = "Docker Compose",
      definition = m%"
        Docker Compose defines and runs multi-container applications.
        A Compose file describes services, the networks they share and the volumes they use for storage.
      "%,
    },
  },

  article = {
    title = "Where containers store data",
    members = [r.concepts.networking.published_port.id],
    sections = [
      concepts.container_writable_layer,
      concepts.named_volume,
      concepts.bind_mount,
      principles.restart_preserves_writable_layer,
      principles.replacement_reuses_mounted_data,
      {
        title = "Trace an image to a running container",
        introduction = m%"
          A native process uses the host environment.
          A virtual machine boots a guest operating system.
          A container packages user-space dependencies in an image and shares the host kernel with other containers.
          That saves setup work across machines, but host paths, networks and runtime settings can still differ.

          A Dockerfile describes how to build an image.
          The build context supplies the files available to copy.
          Docker can reuse a cached step when its instructions and inputs still match.
          A registry distributes images.
          A tag can move to another image, while a digest identifies particular content.
          Publishing another image leaves running containers alone.
          Compare the image ID on the running container with the local image selected for the [release](../integration.md).
        "%,
        examples = [
          {
            body = m%"
          A build copies a dependency lockfile, installs packages, then copies the source.
          Editing only the source can reuse the installation.
          Editing the lockfile invalidates its copy and the following installation in that stage.
        "%
          }
        ],
      },
      {
        title = "Check the running service",
        body = m%"
          Compose describes services, their environment, networks, ports and mounts together.
          On a single Docker host, compare the effective configuration with the running container.
          Check the actual data directory and the mount that covers it.
          A mount can also hide files already present beneath it.
          Pointing a new mount at the right directory protects future writes.
          It cannot restore a discarded writable layer.

          A running process can still fail its health check.
          Match the probe time to service logs and check the same endpoint from the same network.
          Compare CPU and memory use per container with free disk space on the host before attributing a slowdown to one resource.
          Inventory retained volumes and backups before cleanup.
          Removing a volume can destroy data even if every container is replaceable.

          For several hosts, Kubernetes can schedule replacement workloads across machines.
          The cluster needs additional configuration and maintenance, including a way to make persistent data available where the workload runs.
        "%,
      },
      {
        title = "Keep comparison runs separate",
        body = m%"
          Compose normally uses the project directory name for the project name.
          An explicit project name can override it.
          From each disposable project directory, run `docker compose --env-file .env.dev config` with that project’s own environment file in place of `.env.dev`.
          Inspect the resolved project name, published ports and mounts locally because the output can contain secrets.
          Different project names separate default project volumes.
          A shared bind path, external volume or explicitly named volume can still connect the copies to the same data.

          Use the same environment file and project selection for every command.
          With that selection, `up --build --wait` builds images and waits for services to be running or healthy.
          Use `exec` to run a check inside a running service and `logs` to inspect its output.
          Run `down` before starting another copy on the same host ports.
          This removes the project’s containers and networks while retaining named volumes.
          Verify the [starting data](../experiments.md) separately before each case.
        "%,
      },
      tools.docker,
      tools.docker_compose,
    ],
  },
}
