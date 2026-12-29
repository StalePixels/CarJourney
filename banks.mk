# banks.mk: written by sp.py. Do not edit it by hand; run sp.py to change it.

# The bank rules use the file list code of the Makefile that sp.py new writes.
ifndef sp_lst_srcs
$(error banks.mk needs the Makefile of framework 0.2.0 or later. Run tools/sp_upgrade.py of the framework in this folder)
endif

SP_TYPE := nex
SP_LIB := lib/gitinit2gameshit
SP_BANK_NAMES := view own32 own33 own34 own26 own27 own28 own29 own30 own31
SP_BANK_view := 16
SP_BANK_own32 := 32
SP_BANK_own33 := 33
SP_BANK_own34 := 34
SP_BANK_own26 := 26
SP_BANK_own27 := 27
SP_BANK_own28 := 28
SP_BANK_own29 := 29
SP_BANK_own30 := 30
SP_BANK_own31 := 31
SP_PAGE_NAMES := boot disk
SP_PAGE_boot := 40
SP_PAGE_disk := 41

# Each page is linked at 0xC000, where sp_far8 runs it.
SP_PRAGMAS := -pragma-define:CRT_ORG_BANK_20_L=0xC000 -pragma-define:CRT_ORG_BANK_20_H=0xC000

# Output settings for the bank rules; the Makefile sets them (make V=1 prints full commands).
Q ?= @
SAY ?= @echo

# Data files placed by sp.py asset add: a change to one compiles its list again.
SP_ASSETS_main := 
SP_ASSETS_view := 
SP_ASSETS_own32 := gfx/own/own32.bin
SP_ASSETS_own33 := gfx/own/own33.bin
SP_ASSETS_own34 := gfx/own/palettes.bin
SP_ASSETS_own26 := gfx/own/own26.bin
SP_ASSETS_own27 := gfx/own/own27.bin
SP_ASSETS_own28 := gfx/own/own28.bin
SP_ASSETS_own29 := gfx/own/own29.bin
SP_ASSETS_own30 := gfx/own/own30.bin
SP_ASSETS_own31 := gfx/own/own31.bin
SP_ASSETS_boot := 
SP_ASSETS_disk := 

# A bank is compiled only when its list has a file that main memory does not.
# SP_SRCS_NAME is set in the Makefile, after it includes banks.mk.
SP_BANK_OBJS =

# Bank view: 16K bank 16, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_view)),$(TMP_DIR)/bank_view.o)
$(TMP_DIR)/bank_view.o: $(call sp_lst_files,src/view/view.lst) $(SP_ASSETS_view) $(DEPS) | dirs
	$(SAY) "  CC    bank view (src/view/view.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_16 --constsegBANK_16 \
		--datasegBANK_16 --bsssegBANK_16 \
		$(SP_SRCS_view) -o$@

# Bank own32: 16K bank 32, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own32)),$(TMP_DIR)/bank_own32.o)
$(TMP_DIR)/bank_own32.o: $(call sp_lst_files,src/own32/own32.lst) $(SP_ASSETS_own32) $(DEPS) | dirs
	$(SAY) "  CC    bank own32 (src/own32/own32.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_32 --constsegBANK_32 \
		--datasegBANK_32 --bsssegBANK_32 \
		$(SP_SRCS_own32) -o$@

# Bank own33: 16K bank 33, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own33)),$(TMP_DIR)/bank_own33.o)
$(TMP_DIR)/bank_own33.o: $(call sp_lst_files,src/own33/own33.lst) $(SP_ASSETS_own33) $(DEPS) | dirs
	$(SAY) "  CC    bank own33 (src/own33/own33.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_33 --constsegBANK_33 \
		--datasegBANK_33 --bsssegBANK_33 \
		$(SP_SRCS_own33) -o$@

# Bank own34: 16K bank 34, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own34)),$(TMP_DIR)/bank_own34.o)
$(TMP_DIR)/bank_own34.o: $(call sp_lst_files,src/own34/own34.lst) $(SP_ASSETS_own34) $(DEPS) | dirs
	$(SAY) "  CC    bank own34 (src/own34/own34.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_34 --constsegBANK_34 \
		--datasegBANK_34 --bsssegBANK_34 \
		$(SP_SRCS_own34) -o$@

# Bank own26: 16K bank 26, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own26)),$(TMP_DIR)/bank_own26.o)
$(TMP_DIR)/bank_own26.o: $(call sp_lst_files,src/own26/own26.lst) $(SP_ASSETS_own26) $(DEPS) | dirs
	$(SAY) "  CC    bank own26 (src/own26/own26.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_26 --constsegBANK_26 \
		--datasegBANK_26 --bsssegBANK_26 \
		$(SP_SRCS_own26) -o$@

# Bank own27: 16K bank 27, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own27)),$(TMP_DIR)/bank_own27.o)
$(TMP_DIR)/bank_own27.o: $(call sp_lst_files,src/own27/own27.lst) $(SP_ASSETS_own27) $(DEPS) | dirs
	$(SAY) "  CC    bank own27 (src/own27/own27.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_27 --constsegBANK_27 \
		--datasegBANK_27 --bsssegBANK_27 \
		$(SP_SRCS_own27) -o$@

# Bank own28: 16K bank 28, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own28)),$(TMP_DIR)/bank_own28.o)
$(TMP_DIR)/bank_own28.o: $(call sp_lst_files,src/own28/own28.lst) $(SP_ASSETS_own28) $(DEPS) | dirs
	$(SAY) "  CC    bank own28 (src/own28/own28.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_28 --constsegBANK_28 \
		--datasegBANK_28 --bsssegBANK_28 \
		$(SP_SRCS_own28) -o$@

# Bank own29: 16K bank 29, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own29)),$(TMP_DIR)/bank_own29.o)
$(TMP_DIR)/bank_own29.o: $(call sp_lst_files,src/own29/own29.lst) $(SP_ASSETS_own29) $(DEPS) | dirs
	$(SAY) "  CC    bank own29 (src/own29/own29.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_29 --constsegBANK_29 \
		--datasegBANK_29 --bsssegBANK_29 \
		$(SP_SRCS_own29) -o$@

# Bank own30: 16K bank 30, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own30)),$(TMP_DIR)/bank_own30.o)
$(TMP_DIR)/bank_own30.o: $(call sp_lst_files,src/own30/own30.lst) $(SP_ASSETS_own30) $(DEPS) | dirs
	$(SAY) "  CC    bank own30 (src/own30/own30.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_30 --constsegBANK_30 \
		--datasegBANK_30 --bsssegBANK_30 \
		$(SP_SRCS_own30) -o$@

# Bank own31: 16K bank 31, at 0xC000 when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_own31)),$(TMP_DIR)/bank_own31.o)
$(TMP_DIR)/bank_own31.o: $(call sp_lst_files,src/own31/own31.lst) $(SP_ASSETS_own31) $(DEPS) | dirs
	$(SAY) "  CC    bank own31 (src/own31/own31.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_31 --constsegBANK_31 \
		--datasegBANK_31 --bsssegBANK_31 \
		$(SP_SRCS_own31) -o$@

# Page boot: 8K page 40 (first half of 16K bank 20), at 0xC000 to 0xDFFF when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_boot)),$(TMP_DIR)/page_boot.o)
$(TMP_DIR)/page_boot.o: $(call sp_lst_files,src/boot/boot.lst) $(SP_ASSETS_boot) $(DEPS) | dirs
	$(SAY) "  CC    page boot (src/boot/boot.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_20_L --constsegBANK_20_L \
		--datasegBANK_20_L --bsssegBANK_20_L \
		$(SP_SRCS_boot) -o$@

# Page disk: 8K page 41 (second half of 16K bank 20), at 0xC000 to 0xDFFF when mapped.
SP_BANK_OBJS += $(if $(strip $(SP_SRCS_disk)),$(TMP_DIR)/page_disk.o)
$(TMP_DIR)/page_disk.o: $(call sp_lst_files,src/disk/disk.lst) $(SP_ASSETS_disk) $(DEPS) | dirs
	$(SAY) "  CC    page disk (src/disk/disk.lst)"
	$(Q)$(CC) $(CFLAGS) -c \
		--codesegBANK_20_H --constsegBANK_20_H \
		--datasegBANK_20_H --bsssegBANK_20_H \
		$(SP_SRCS_disk) -o$@
