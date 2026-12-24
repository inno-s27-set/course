# Teaching examples for proposed concepts

See the [wiki](../../wiki/README.md#concepts) for definitions and the [author guide](../helpers/README.md#edit-a-concept) for course coverage.

## [CONCEPT/containers/storage/container_writable_layer](../../wiki/containers/storage.md#container_writable_layer)

> **Example.**
> In the [storage investigation](../plans/containers.md#worked-example), the database writes to `/data`.
> If the only [volume](../../wiki/containers/storage.md#named_volume) is mounted at `/backup`, writes to `/data` go to the writable layer.
> The presence of a volume alone tells us little about a particular file.

## [CONCEPT/containers/storage/named_volume](../../wiki/containers/storage.md#named_volume)

> **Example.**
> In the [storage investigation](../plans/containers.md#worked-example), `records:/data` mounts the volume named `records` at `/data`.
> Another volume named `scratch` can appear at the same destination in a replacement container.
> The path alone cannot identify the volume.

## [CONCEPT/containers/storage/bind_mount](../../wiki/containers/storage.md#bind_mount)

> **Example.**
> In the [storage investigation](../plans/containers.md#worked-example), compare `./records:/data` with `records:/data` in Compose.
> The first uses a host directory and the second uses a [named volume](../../wiki/containers/storage.md#named_volume).
> Both expose the same destination, so inspect the mount type and source to tell them apart.

## [CONCEPT/networking/loopback_address](../../wiki/networking.md#loopback_address)

> **Example.**
> In the [staging example](../plans/networking.md#worked-example), opening an SSH shell moves the command to the VM.
> The laptop browser still uses the laptop’s loopback unless a local listener forwards its request.

## [CONCEPT/networking/published_port](../../wiki/networking.md#published_port)

> **Example.**
> In the [staging example](../plans/networking.md#worked-example), `127.0.0.1:8080:80` publishes container port 80 on the VM’s [loopback](../../wiki/networking.md#loopback_address) port 8080.
> The laptop needs a mapping on the VM address it can reach, even if the server inside the container already listens on all interfaces.

## [CONCEPT/access/authorization](../../wiki/access.md#authorization)

> **Example.**
> In the [poll example](../plans/security.md#worked-example), both teachers have valid sessions but only the owner may close that poll.

## [CONCEPT/testing/test_oracle](../../wiki/testing.md#test_oracle)

> **Example.**
> In the [vote example](../plans/testing.md#worked-example), the expected total accepts two different distributions.

## [CONCEPT/testing/measurement_boundary](../../wiki/testing.md#measurement_boundary)

> **Example.**
> In the [results example](../plans/quality.md#worked-example), the client waits for the response body after handler work has finished.

## [CONCEPT/database/composite_key](../../wiki/database.md#composite_key)

> **Example — Lecture Polls.**
> In the [current choices view](../plans/database.md#worked-example), a voter can appear in several polls and a poll can have many voters.
> The pair identifies one current choice. It can repeat in a history of changes.

## [CONCEPT/database/current_state_and_event_history](../../wiki/database.md#current_state_and_event_history)

> **Example — Lecture Polls.**
> In the [vote investigation](../plans/database.md#worked-example), a current B could follow an A or be the voter’s first choice.
> To tell which happened, inspect the accepted events.
