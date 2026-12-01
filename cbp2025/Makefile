# /*
# 
# Copyright (c) 2019, North Carolina State University
# All rights reserved.
# 
# Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:
# 
# 1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
# 
# 2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
# 
# 3. The names “North Carolina State University”, “NCSU” and any trade-name, personal name,
# trademark, trade device, service mark, symbol, image, icon, or any abbreviation, contraction or
# simulation thereof owned by North Carolina State University must not be used to endorse or promote products derived from this software without prior written permission.
# 
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
# SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF
# THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
# 
# */
# 
# // Author: Eric Rotenberg (ericro@ncsu.edu)

CC = g++
OPT = -O3
CPPFLAGS = -std=c++17 $(OPT)

OBJ = cond_branch_predictor_interface.o my_cond_branch_predictor.o
DEPS = cbp.h my_cond_branch_predictor.h lib/core_lookahead.h

DEBUG=0
ifeq ($(DEBUG), 1)
	CC += -ggdb3
endif


.PHONY: clean lib FORCE

all: cbp cbp_runlts

lib: lib/libcbp.a

# Let the submake check library dependencies on each invocation. Link again
# when the actual archive timestamp changes.
lib/libcbp.a: FORCE
	$(MAKE) -C lib DEBUG=$(DEBUG)

cbp: $(OBJ) lib/libcbp.a
	$(CC) $(CPPFLAGS) -o $@ $^ -lz

cond_branch_predictor_interface.o: cbp2016_tage_sc_l.h lib/sim_common_structs.h

%.o: %.cc $(DEPS)
	$(CC) $(CPPFLAGS) -c -o $@ $<

# The same simulator with RUNLTS (CBP2025 winner, from its workshop release) in place of TAGE-SC-L.
RUNLTS_DIR = predictors/runlts
RUNLTS_OBJ = $(RUNLTS_DIR)/cond_branch_predictor_interface.o $(RUNLTS_DIR)/my_cond_branch_predictor.o

cbp_runlts: $(RUNLTS_OBJ) lib/libcbp.a
	$(CC) $(CPPFLAGS) -o $@ $^ -lz

$(RUNLTS_DIR)/%.o: $(RUNLTS_DIR)/%.cc $(RUNLTS_DIR)/my_cond_branch_predictor.h lib/core_lookahead.h
	$(CC) $(CPPFLAGS) -I. -c -o $@ $<


clean:
	rm -f *.o cbp cbp_runlts $(RUNLTS_DIR)/*.o
	make -C lib clean
