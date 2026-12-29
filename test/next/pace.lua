-- Prints the time of each change of the clock, the speed and the car's place.
-- CAR_MAP: the link map of the build.
local m = manager.machine
local mem = m.devices[":maincpu"].spaces["program"]
local g
for l in io.lines(os.getenv("CAR_MAP")) do
    local a = l:match("^_g%s+= %$(%x+)")
    if a then g = tonumber(a, 16) end
end
local last
pace_frames = emu.add_machine_frame_notifier(function()
    local t = m.time:as_double()
    if t < 13 then return end
    local s = string.format("%02d:%02d speed %d fuel %d at %d,%d left %d limit %d", mem:read_u8(g + 4), mem:read_u8(g + 5),
        mem:read_u8(g + 17), mem:read_u8(g + 18), mem:read_u8(g + 36), mem:read_u8(g + 37), mem:read_i16(g + 31), mem:read_u8(g + 44))
    if s ~= last then print(string.format("PACE %.2f %s", t, s)) last = s end
end)
