-- A player that chooses keys at random, for the program on the Next. It writes
-- the same log as test/original.lua does for the original, so that
-- test/host/replay.c can play it again. CAR_MAP: the link map of the build.
-- CAR_LOG: the log. CAR_SNAPS: a folder for a picture of each kind of screen, or
-- nothing. CAR_SHOW: a list such as "0,2,8": each message shows as the next of
-- these, and each end as the next of CAR_ENDS. The state stays as it is. CAR_BOT: the player's number. CAR_SCENE: year or rich.
local m = manager.machine
local cpu = m.devices[":maincpu"]
local mem = cpu.spaces["program"]
local code = cpu.spaces["opcodes"] or mem
local at = {}
for l in io.lines(os.getenv("CAR_MAP")) do
    local n, a = l:match("^(%S+)%s+= %$(%x+)")
    if n then at[n:gsub("^%w+_c__", "_")] = tonumber(a, 16) & 0xffff end
end
local function need(n) return at[n] or error("no " .. n .. " in the map") end
local g = need("_g")
local log = assert(io.open(os.getenv("CAR_LOG"), "w"))
math.randomseed(tonumber(os.getenv("CAR_BOT") or "1"))
local bag = os.getenv("CAR_BAG") or "EEESSSSSS11112222222233300098645777"
local function hex(a, n)
    local t = {}
    for i = a, a + n - 1 do t[#t + 1] = string.format("%02x", mem:read_u8(i)) end
    return table.concat(t)
end
local function b(o, n) return hex(g + o, n or 1) end
local function state(all)
    local balance = mem:read_i16(g + 51)
    local n, c = math.abs(balance), {}
    for i = 1, 3 do c[i] = n > 0 and (n - 1) % 10 + 1 or 0 n = (n - c[i]) // 10 end
    local none = mem:read_u8(g + 16) == 0xff
    local t = { b(2, 5), b(14), b(10), b(16) .. b(20), b(11), b(62, 2), b(13), b(17) .. b(21, 10), b(18), b(59) .. b(54, 3),
        b(31, 2), b(19) .. b(35), b(46), b(48) .. b(47), b(36, 2), string.format("%02x%02x%02x00", c[1], c[2], c[3]),
        string.format("%02x", n), b(64), b(49), b(0, 2), b(65 + 260 + 140, 16) }
    if all then
        t[#t + 1] = b(65, 20 * mem:read_u8(g + 62))
        t[#t + 1] = b(65 + 260, 20 * mem:read_u8(g + 63))
    end
    return table.concat(t, " ")
end
local zeros, minutes, on = 0, 0, false
-- Pictures: the first time that a screen comes, its keys wait until it is saved.
local show = {}
for n in (os.getenv("CAR_SHOW") or ""):gmatch("%d+") do show[#show + 1] = tonumber(n) end
local over = false
local folder, seen, wanted, frames = os.getenv("CAR_SNAPS"), {}, nil, 0
local function want(name)
    if folder and not wanted and not seen[name] then seen[name] = true wanted = name frames = 45 end
end
snap_frames = emu.add_machine_frame_notifier(function()
    if over and not wanted then m:exit() end
    if not wanted then return end
    frames = frames - 1
    if frames <= 0 then
        m.screens[":screen"]:snapshot(folder .. "/" .. wanted .. ".png")
        wanted = nil
    end
end)
local function line(s)
    if zeros > 0 then log:write("Z ", zeros, "\n") zeros = 0 end
    log:write(s, "\n")
end
local function hook(name, f)
    local a = need(name)
    return code:install_read_tap(a, a, name, function(o, d)
        -- Before the game starts, other code is at the same address.
        if (on or name == "_chance_start") and cpu.state["PC"].value == a then return f(d) end
    end)
end
random_taps = {
    hook("_chance_start", function() mem:write_u16(cpu.state["SP"].value + 2, 1234) on = true end),
    hook("_key_get", function()
        local k = 0
        if not wanted and math.random() > 0.4 then
            local n = math.random(#bag)
            k = bag:sub(n, n)
            k = k == "E" and 13 or k == "S" and 32 or k:byte()
        end
        mem:write_u8(need("_key_last"), k)
        if k == 0 then zeros = zeros + 1 else line("K " .. k .. " " .. state(true)) end
    end),
    hook("_key_down", function()
        local k = math.random() < 0.3 and 0x32 or math.random() < 0.1 and 0x33 or 0
        mem:write_u8(need("_key_now"), k)
        line("D " .. k)
    end),
    hook("_minute", function()
        local s = os.getenv("CAR_SCENE")
        if minutes == 0 and s == "year" then
            for o, v in pairs { [2] = 11, [3] = 30, [4] = 18 } do mem:write_u8(g + o, v) end
        elseif minutes == 0 and s == "rich" then
            mem:write_i16(g + 51, 10105)
        end
        minutes = minutes + 1
        if minutes % 7 == 0 then line("M " .. state(false)) end
    end),
    hook("_view_news", function()
        local sp = cpu.state["SP"].value
        local n = mem:read_u8(sp + 2)
        if n ~= 12 and #show > 0 then n = table.remove(show, 1) mem:write_u8(sp + 2, n) end
        if n ~= 12 then want("news" .. n) end
    end),
    hook("_view_end", function()
        local sp = cpu.state["SP"].value
        if os.getenv("CAR_ENDS") then mem:write_u8(sp + 2, tonumber(os.getenv("CAR_ENDS"))) end
        wanted = nil
        want("end" .. mem:read_u8(sp + 2))
    end),
    hook("_view_booked", function() want("booked" .. mem:read_u8(g + 63)) end),
    hook("_view_limit", function() want("limit" .. mem:read_u8(g + 45)) end),
    hook("_view_account", function() want("account" .. mem:read_u8(g + 8) .. (mem:read_i16(g + 51) < 0 and "debt" or "")) end),
    hook("_view_wait", function() return 0xc9 end),     -- no delays
    hook("_game_over", function()
        line("O " .. state(true))
        log:flush()
        over, on = true, false
    end),
}
