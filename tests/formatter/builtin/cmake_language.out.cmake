cmake_language(
    EVAL CODE
        "message(STATUS TRUE)"
)

cmake_language(
    PRINT_PROPERTIES
        TARGETS foo bar
        DEFERRED
        FOLLOW_DEPENDENCIES
        ALL
            PROPERTY_NAME_REGEX
                "regex"
            PROPERTY_VALUE_REGEX
                regex________________________________________
        NAMED foo bar baz
)
