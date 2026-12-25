let r = import "../registry.ncl" in
{
  title = "Data loss after redeployment",
  topics = [r.topics."containers/storage".id, r.topics.database.id],
  terms = [
    r.concepts."containers/storage".named_volume.id,
    r.principles."containers/storage".restart_preserves_writable_layer.id,
    r.principles."containers/storage".replacement_reuses_mounted_data.id,
    r.concepts.database.composite_key.id,
  ],
  body = m%"
    A fictional greenhouse keeps a SQLite database at `/data/plants.db`.
    The entry for tray 4 in house A survives a container restart.
    After redeployment the application shows an empty tray.
    Did someone delete the entry?

    ## Predict what a changed mount would explain

    A restart preserves even files in the container’s writable layer.
    A replacement gives us a stronger test.
    If it mounts a fresh volume at the same path, the application should see an empty database after initialization.
    The original volume should still hold the entry.

    ## Compare the containers

    The deployment log records the following observations on the same Docker host.

    | Observation        | Container ID | Volume at `/data` | Tray A, 4 |
    | ------------------ | ------------ | ----------------- | --------- |
    | After saving       | `a721`       | `spring`          | basil     |
    | After restart      | `a721`       | `spring`          | basil     |
    | After redeployment | `b835`       | `summer`          | empty     |

    The ID changed, so the container was replaced.
    The destination stayed the same, but the volume name changed.
    Neither observation proves that the first write committed.

    ## Check the committed row

    Each house numbers its trays independently.
    The primary key is `(house, tray)`.
    After the writer closes, a separate read-only connection to each database runs the same query.

    ```sql
    SELECT crop FROM plants WHERE house = 'A' AND tray = 4;
    ```

    The database on `spring` returns `basil`.
    The one on `summer` returns no rows.
    The original record is intact.
    A query by tray alone could have found basil in another house.

    ## Test recovery with another replacement

    In this disposable setup, stop the writer and retain both volumes.
    Start container `c946` with the same image and settings as `b835`, changing only the volume at `/data` back to `spring`.
    Without entering the crop again, the query returns `basil` and the application shows basil in house A, tray 4.
    This confirms recovery for that record.
    It says nothing about other trays or writes made on `summer`.
    If the query succeeded but the display stayed empty, the next check would be which database file the application opened.
  "%,
}
