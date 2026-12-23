let summarize = import "coverage.ncl" in
let material = import "lecture.ncl" in
{
  mentioned_tools = [],
  demonstrated_tools = std.array.dedup (std.array.flatten
    (std.array.map (fun a => std.record.values a.operation_tools) activities)),
  minutes = 90,
  focus = material.focus,
  activities = std.array.map (fun a => a & material.prompts."%{a.id}" & summarize material a.id) [
    {
      id = "keys",
      actor = "staff",
      minutes = 15,
    },
    {
      id = "identify",
      actor = "student",
      minutes = 10,
      requires = ["keys"],
      no_operation = "Annotate printed rows.",
    },
    {
      id = "history",
      actor = "student",
      minutes = 15,
      requires = ["identify"],
      no_operation = "Tally ordered changes on paper.",
    },
    {
      id = "lookup",
      actor = "staff",
      minutes = 20,
      requires = ["history"],
    },
    {
      id = "group",
      actor = "staff",
      minutes = 15,
      requires = ["lookup"],
    },
    {
      id = "forecast-counts",
      actor = "student",
      minutes = 15,
      requires = ["group"],
      no_operation = "Predict grouped results from the projected rows.",
    },
  ],
}
