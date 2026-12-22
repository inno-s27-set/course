# Keep the original task budgets until individual exercises have been rehearsed.
fun key tasks exercises =>
  let budget = std.array.fold_left (fun total task => total + std.array.at 0 task) 0 tasks in
  {
    id = key,
    title = std.string.join ". " (std.array.map (std.array.at 1) tasks),
    minutes = budget,
    schedule = [{ drafts = exercises, minutes = budget }],
  }
