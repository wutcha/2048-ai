.PHONY: fast2048
fast2048:
	g++ -std=c++20 -O2 -Wall -Wextra -shared -fPIC $$(python -m pybind11 --includes) \
	    engine_cpp/board.cpp engine_cpp/expectimax.cpp engine_cpp/bind.cpp \
	    -o fast2048$$(python -c "import sysconfig; print(sysconfig.get_config_var('EXT_SUFFIX'))")