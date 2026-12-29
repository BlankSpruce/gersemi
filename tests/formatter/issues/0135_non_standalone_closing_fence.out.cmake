# fmt: off
set(SOURCES # fmt: on
    a.c
    b.c
)
# fmt: off
set(X   1)
# fmt: on
add_library(demo ${SOURCES})
install(TARGETS demo)
