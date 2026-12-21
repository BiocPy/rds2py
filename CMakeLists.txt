cmake_minimum_required(VERSION 3.24)

project(rds2py
    VERSION 1.0.0
    DESCRIPTION "Building the rds shared library"
    LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)

include(FetchContent)

find_package(ZLIB)
if(NOT ZLIB_FOUND)
    set(CMAKE_POSITION_INDEPENDENT_CODE ON)
    set(ZLIB_BUILD_EXAMPLES OFF CACHE BOOL "" FORCE)
    FetchContent_Declare(
        zlib
        GIT_REPOSITORY https://github.com/madler/zlib
        GIT_TAG v1.3.1
    )
    FetchContent_MakeAvailable(zlib)
    set(BYTEME_FIND_ZLIB OFF CACHE BOOL "" FORCE)
endif()

# Importing all of the dependencies with pinned versions (even for transitive dependencies).
FetchContent_Declare(
    rds2cpp
    GIT_REPOSITORY https://github.com/LTLA/rds2cpp
    GIT_TAG v1.3.1
)

FetchContent_Declare(
    byteme
    GIT_REPOSITORY https://github.com/LTLA/byteme
    GIT_TAG v2.1.3
)

FetchContent_Declare(
    sanisizer
    GIT_REPOSITORY https://github.com/LTLA/sanisizer
    GIT_TAG v0.2.2
)

FetchContent_MakeAvailable(byteme)
FetchContent_MakeAvailable(sanisizer)
FetchContent_MakeAvailable(rds2cpp)

pybind11_add_module(lib_rds_parser
    lib/src/rdswrapper.cpp
)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    target_compile_options(lib_rds_parser PRIVATE -Wall -Wpedantic -Wextra)
endif()

set_property(TARGET lib_rds_parser PROPERTY CXX_STANDARD 17)
target_link_libraries(lib_rds_parser PRIVATE rds2cpp)

if(NOT ZLIB_FOUND)
    target_link_libraries(lib_rds_parser PRIVATE zlibstatic)
    target_include_directories(lib_rds_parser PRIVATE "${zlib_SOURCE_DIR}" "${zlib_BINARY_DIR}")
endif()

install(TARGETS lib_rds_parser LIBRARY DESTINATION ${SKBUILD_PROJECT_NAME} COMPONENT python)
