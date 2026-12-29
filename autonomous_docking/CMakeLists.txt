cmake_minimum_required(VERSION 3.8)
project(swarm_bot CXX)
set(CMAKE_CXX_STANDARD 17)

find_package(ament_cmake REQUIRED)
find_package(gz_plugin_vendor REQUIRED)
find_package(gz_sim_vendor REQUIRED)
find_package(gz-plugin2 REQUIRED COMPONENTS register)
find_package(gz-sim8 REQUIRED)

# Gazebo plugin that docks and undocks robots while the simulation runs
add_library(SwarmDock SHARED src/SwarmDock.cc)
target_link_libraries(SwarmDock gz-plugin2::register gz-sim8::gz-sim8)
# Link only the libraries it really uses, not Gazebo's whole GUI stack
target_link_options(SwarmDock PRIVATE LINKER:--as-needed)

install(TARGETS SwarmDock LIBRARY DESTINATION lib/${PROJECT_NAME})
install(DIRECTORY urdf launch meshes worlds DESTINATION share/${PROJECT_NAME})
install(PROGRAMS scripts/teleop_swarm.py scripts/dock_manager.py scripts/auto_dock.py DESTINATION lib/${PROJECT_NAME})
ament_package()
