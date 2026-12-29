/* Start-up, then the game. Interrupts are off until low_start. */
#include <stdint.h>
#include <setjmp.h>
#include <arch/zxn.h>
#include <intrinsic.h>

#include "mem/mem.h"
#include "layer2/layer2.h"
#include "spooge.h"
#include "play/low.h"

void game_run(uint16_t seed);

/* 0x8000 to 0xBFFF of the original, from the block on the tape that starts at
 * 215 with 0x4000. */
static orig_read_t block = { 0, 215UL + 0x4000, 0x4000, PAGE_ORIG + 2, 0 };

static jmp_buf start;

void again(void)
{
    longjmp(start, 1);
}

int main(void)
{
    intrinsic_di();
    ZXN_NEXTREG(REG_TURBO_MODE, 0x03);      /* 28 MHz */
    sp_far8(boot_run, SPO_PAGE_BOOT);
    while (sp_far8_ptr(orig_read, &block, SPO_PAGE_DISK) != (void *)SPO_OK)
        ;
    ZXN_NEXTREGA(REG_MMU6, VIEW_BANK * 2);   /* and there it stays */
    ZXN_NEXTREGA(REG_MMU7, VIEW_BANK * 2 + 1);
    low_start();
    setjmp(start);
    game_run(chance_seed());
    return 0;
}
