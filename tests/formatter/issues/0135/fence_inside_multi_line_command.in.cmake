# fmt: off
set(FLAGS   -O2)
set(SOURCES
  a.c   b.c # fmt: on
)
add_library(demo             ${SOURCES})
