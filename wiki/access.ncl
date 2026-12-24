fun r => {
  title = "Who can change a resource?",
  sections = [
    {
      key = "authorization", kind = "concept", course_id = "CONCEPT-006",
      title = "Authorization",
      definition = m%"
        Authorization determines whether an actor may perform an action on a particular resource. Authentication establishes identity.
      "%,
      example = "Two users sign in and open a shared document. The owner can delete it. The reader can view it but receives an error when trying to delete it.",
    },
  ],
}
