add_custom_rule(swig_python FROM_RULE swig
                            CONFIGURATOR FOR_FILE_SET python_configurator CHAIN
                                         FOR_SOURCE cxx_configurator__________________________________________________ OVERRIDE)
