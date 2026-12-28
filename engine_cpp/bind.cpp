#include <pybind11/pybind11.h>
#include "expectimax.h"

namespace py = pybind11;

PYBIND11_MODULE(fast2048, m) {
    init_tables();
    
    py::class_<ExpectimaxAgent>(m, "ExpectimaxAgent")
        .def(py::init<int>(), py::arg("depth"))
        .def("choose_move", [](ExpectimaxAgent& agent, Board b) {
            return static_cast<int>(agent.choose_move(b));
        });
}