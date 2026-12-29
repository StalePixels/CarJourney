-- Runs the original in MAME's 48K Spectrum. It puts the tape's block in memory
-- as the ROM would load it, and starts the original's own decoder.
-- CAR_TAPE: the original. CAR_OUT: a folder for the output. CAR_SEED: the random
-- seed, set when the game starts. CAR_KEYS: "TIME KEY,TIME KEY...", with the
-- time in seconds from the start of the game. CAR_DUMPS: times at which the
-- memory from 0x4000 is saved. CAR_END: the time of the end.
local m = manager.machine
local cpu = m.devices[":maincpu"]
local mem = cpu.spaces["program"]
local code = cpu.spaces["opcodes"]      -- MAME fetches the opcodes from here
local OUT = os.getenv("CAR_OUT")
local f = assert(io.open(os.getenv("CAR_TAPE"), "rb"))
f:seek("set", 215)
local block = f:read(42151)
f:close()
local fields = {}
for _, p in pairs(m.ioport.ports) do
    for n, x in pairs(p.fields) do fields[(n:match("^(%w)%f[%W]") or n):lower()] = x end
end
fields.space, fields.enter = fields["space"] or fields.space, fields["enter"] or fields.enter
local keys, dumps = {}, {}
for t, k in (os.getenv("CAR_KEYS") or ""):gmatch("([%d%.]+) ([^,]+)") do keys[#keys + 1] = { tonumber(t), k } end
for t in (os.getenv("CAR_DUMPS") or ""):gmatch("[%d%.]+") do dumps[#dumps + 1] = tonumber(t) end
local finish = tonumber(os.getenv("CAR_END") or "60")
local started, held = nil, {}
if os.getenv("CAR_FIELDS") then for n in pairs(fields) do print("FIELD", n) end end

seed_tap = code:install_read_tap(0x61ae, 0x61ae, "seed", function()
    -- The call that seeds the numbers has returned.
    if started and os.getenv("CAR_SEED") then
        local s = tonumber(os.getenv("CAR_SEED"))
        for _, a in ipairs { 0x9886, 0x9888 } do mem:write_u16(a, s) end
    end
end)
-- CAR_TIMES: a file that gets the time of each write to the minute of the clock,
-- the speed and the load, with the place in the code.
if os.getenv("CAR_TIMES") then
    local log = assert(io.open(os.getenv("CAR_TIMES"), "w"))
    local names = { [0xc2fe] = "minute", [0xe7a9] = "speed", [0xe7b9] = "fuel" }
    time_tap = mem:install_write_tap(0xc2fe, 0xe7b9, "times", function(a, v)
        if started and names[a] then
            log:write(string.format("%.4f %s %d %04x\n", m.time:as_double() - started, names[a], v, cpu.state["PC"].value))
        end
    end)
end
-- CAR_LOG: a player that chooses keys at random, from CAR_BOT. The log has a line
-- for each time the original asks for a key, and its state after each key and at
-- each minute. test/host/replay.c plays the same keys.
if os.getenv("CAR_LOG") then
    local log = assert(io.open(os.getenv("CAR_LOG"), "w"))
    math.randomseed(tonumber(os.getenv("CAR_BOT") or "1"))
    local bag = os.getenv("CAR_BAG") or "EEESSSSSS11112222222233300098645777"
    local quiet = tonumber(os.getenv("CAR_QUIET") or "0.4")
    local ranges = { { 0xc2fb, 5 }, { 0xc300, 1 }, { 0xe490, 1 }, { 0xe492, 2 }, { 0xe495, 1 }, { 0xe79b, 2 },
        { 0xe7a7, 1 }, { 0xe7a9, 11 }, { 0xe7b9, 1 }, { 0xe7bc, 4 }, { 0xe7c2, 2 }, { 0xe7c5, 2 }, { 0xe7c8, 1 }, { 0xe7ca, 2 },
        { 0xe7e8, 2 }, { 0xe7ea, 4 }, { 0xe7f3, 1 }, { 0xe7f9, 1 }, { 0xe7fd, 1 }, { 0x9886, 2 } }
    local function hex(a, n)
        local t = {}
        for i = a, a + n - 1 do t[#t + 1] = string.format("%02x", mem:read_u8(i)) end
        return table.concat(t)
    end
    local function state(all)
        local t = {}
        for _, r in ipairs(ranges) do t[#t + 1] = hex(r[1], r[2]) end
        t[#t + 1] = hex(0xe7ce, 16)
        if all then
            t[#t + 1] = hex(0xe498, 20 * mem:read_u8(0xe79b))
            t[#t + 1] = hex(0xe704, 20 * mem:read_u8(0xe79c))
        end
        return table.concat(t, " ")
    end
    local zeros = 0
    local function line(s)
        if zeros > 0 then log:write("Z ", zeros, "\n") zeros = 0 end
        log:write(s, "\n")
    end
    local minutes = 0
    log_taps = {
        code:install_read_tap(0x989e, 0x989e, "poll", function(a)
            if not started then return end
            local k = 0
            if math.random() > quiet then
                local n = math.random(#bag)
                k = bag:sub(n, n)
                k = k == "E" and 13 or k == "S" and 32 or k:byte()
            end
            local flags = mem:read_u8(0x5c3b)
            mem:write_u8(0x5c3b, k > 0 and flags | 0x20 or flags & 0xdf)
            mem:write_u8(0x5c08, k)
            if k == 0 then zeros = zeros + 1 else line("K " .. k .. " " .. state(true)) end
        end),
        code:install_read_tap(0x786e, 0x786e, "held", function(a)
            local k = math.random() < 0.3 and 0x32 or math.random() < 0.1 and 0x33 or 0
            cpu.state["A"].value = k
            line("D " .. k)
        end),
        code:install_read_tap(0x721e, 0x721e, "delay", function(a)
            if not started then return end
            return 0xc9             -- no delay
        end),
        code:install_read_tap(0x700e, 0x700e, "minute", function(a)
            -- CAR_SCENE: a game close to its end, from the first minute on.
            if minutes == 0 and os.getenv("CAR_SCENE") == "year" then
                for i, v in ipairs { 11, 30, 18 } do mem:write_u8(0xc2fa + i, v) end
            elseif minutes == 0 and os.getenv("CAR_SCENE") == "rich" then
                for a, v in pairs { [0xe7ea] = 5, [0xe7eb] = 10, [0xe7ec] = 10, [0xe7f3] = 9 } do mem:write_u8(a, v) end
            end
            minutes = minutes + 1
            if minutes % 7 == 0 then line("M " .. state(false)) end
        end),
        code:install_read_tap(0x816e, 0x816e, "over", function(a)
            line("O " .. state(true))
            log:close()
            m:exit()
        end),
    }
end
local function dump(name)
    local o = assert(io.open(OUT .. "/" .. name .. ".bin", "wb"))
    o:write(mem:read_range(0x4000, 0xffff, 8))
    o:close()
end
frames = emu.add_machine_frame_notifier(function()
    local now = m.time:as_double()
    if not started then
        if now < 2.5 then return end
        for i = 1, #block do mem:write_u8(0x3fff + i, block:byte(i)) end
        cpu.state["SP"].value = 0x5fb0
        cpu.state["PC"].value = 0xe477
        started = now
        return
    end
    local t = now - started
    for i = #held, 1, -1 do
        if t >= held[i][2] then held[i][1]:clear_value() table.remove(held, i) end
    end
    while keys[1] and t >= keys[1][1] do
        local x = fields[keys[1][2]]
        if x then x:set_value(1) held[#held + 1] = { x, t + 0.12 } else print("no key " .. keys[1][2]) end
        table.remove(keys, 1)
    end
    while dumps[1] and t >= dumps[1] do
        dump(string.format("m%06.1f", dumps[1]))
        table.remove(dumps, 1)
    end
    if t >= finish then m:exit() end
end)
