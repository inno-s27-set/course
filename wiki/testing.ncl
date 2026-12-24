fun r => {
  title = "Checking results and measuring time",
  sections = [
    {
      key = "test_oracle", kind = "concept", course_term = true,
      title = "Test oracle",
      definition = m%"
        A test oracle is the rule used to decide whether an observed result is acceptable. The same input can expose different defects depending on what the check compares.
      "%,
      examples = [{body = "A basket should contain two apples and one pear. A test that checks only the total of three items also accepts three pears. Checking each quantity catches the error."}],
    },
    {
      key = "measurement_boundary", kind = "concept", course_term = true,
      title = "Measurement boundary",
      definition = m%"
        A measurement boundary specifies where observation begins and ends. The same request has different elapsed times at the client and inside the handler.
      "%,
      examples = [{body = "A handler takes 40 ms to prepare a download. The client measures 200 ms from sending the request to receiving the last byte. The client’s timer includes time spent transferring the file."}],
    },
  ],
}
