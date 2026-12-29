set(SOURCES # fmt: off
    a.c b.c
    # fmt: on
    c.c
    d.c
    e.c
)
# fmt: off
set(X   1)
# fmt: on
add_library(demo ${SOURCES})
install(TARGETS demo)
