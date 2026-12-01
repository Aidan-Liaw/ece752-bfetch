#pragma once
// A B-Fetch walk begins from current architectural state. Lookup may read
// live trained tables; every write from these methods belongs to the walk.
// For a conditional push, predict(pc) must have supplied the metadata for
// that same branch in this walk. The direction passed to push is the path
// being followed (which may be forced by oracle scoring). An unconditional
// push needs no direction lookup. A new begin discards the previous walk.

#include <cstdint>

struct CoreLookahead
{
    virtual void begin() = 0;
    virtual bool predict(uint64_t pc) = 0;
    virtual void push(uint64_t pc, bool cond, bool indirect, bool taken, uint64_t target) = 0;
    // Overwrite one register value in the lookahead copy. Only predictors that read register
    // values, like RUNLTS, need it.
    virtual void set_reg(uint64_t reg, uint64_t value) {}
    virtual ~CoreLookahead() = default;
};

// Defined next to the predictor, in cond_branch_predictor_interface.cc.
CoreLookahead *get_core_lookahead();
