test_that("greet works (smoke test)", {
  expect_equal(greet(), "Hello, world!")
  expect_equal(greet("researcher"), "Hello, researcher!")
})
