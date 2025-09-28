REGISTERS = {
    "R0": 0b00,
    "R1": 0b01,
    "R2": 0b10,
    "R3": 0b11,
}

ALU_OPS = {
    "ADD": 0b00,
    "SUB": 0b01,
    "AND": 0b10,
    "XOR": 0b11,
}

def assemble_line(line):
    parts = line.strip().replace(",", "").split()
    if not parts:
        return None
    instr = parts[0].upper()

    if instr == "LOAD":
        reg = REGISTERS[parts[1].upper()]
        imm = int(parts[2], 0) & 0xF
        return (0b01 << 6) | (reg << 4) | imm

    elif instr == "ALU":
        op = ALU_OPS[parts[1].upper()]
        reg_a = REGISTERS[parts[2].upper()]
        reg_b = REGISTERS[parts[3].upper()]
        return (0b00 << 6) | (op << 4) | (reg_a << 2) | reg_b

    elif instr == "COPY":
        src = REGISTERS[parts[1].upper()]
        dst = REGISTERS[parts[2].upper()]
        return (0b10 << 6) | (src << 4) | (dst << 2)

    elif instr == "JNZ":
        addr = int(parts[1], 0) & 0xF
        return (0b11 << 6) | addr

    else:
        raise ValueError(f"Unknown instruction: {instr}")

def assemble(program):
    machinecode = []
    for line in program.splitlines():
        line = line.strip()
        if not line or line.startswith(";"):
            continue
        mc = assemble_line(line)
        if mc is not None:
            machinecode.append(mc)
    return machinecode

def assemble_file(filename):
    with open(filename, "r") as f:
        program = f.read()
    mc = assemble(program)

    # pad tot 16 ROM entries
    while len(mc) < 16:
        mc.append(0)

    return mc

if __name__ == "__main__":
    # voorbeeld: lees uit "program.asm"
    rom = assemble_file("program.asm")

    print("ROM in binair:")
    for i, val in enumerate(rom):
        print(f"{i:02}: {val:08b}")

 

