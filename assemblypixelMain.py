import tkinter as tk

class VirtualMachine:
    def __init__(self):
        self.registers = {'R1': 0, 'R2': 0, 'R3': 0, 'UVR': 100}
        self.pc = 0
        self.running = True
        self.output = ""

    def reset(self):
        self.registers = {'R1': 0, 'R2': 0, 'R3': 0, 'UVR': 100}
        self.pc = 0
        self.running = True
        self.output = ""

    def execute(self, instructions):
        self.reset()
        lines = instructions.strip().split('\n')
        while self.running and self.pc < len(lines):
            instr = lines[self.pc].strip().split()
            if not instr:
                self.pc += 1
                continue
            cmd = instr[0].upper()
            args = instr[1:]

            try:
                if cmd == 'LOAD':
                    reg, val = args
                    self.registers[reg] = val
                elif cmd == 'ADD':
                    reg1, reg2 = args
                    self.registers[reg1] += self.registers[reg2]
                elif cmd == 'PRINT':
                    reg = args[0]
                    self.output += f"{reg} = {self.registers[reg]}\n"
                elif cmd == 'HALT':
                    self.running = False
                elif cmd == 'CLEAR':
                    reg = args[0]
                    if reg in self.registers:
                        self.registers[reg] = 0
                    else:
                        self.output += f"Ошибка: нет регистра {reg}\n"
                else:
                    self.output += f"Ошибка: неизвестная команда {cmd}\n"
            except Exception as e:
                self.output += f"Ошибка в строке {self.pc + 1}: {e}\n"
                self.running = False

            self.pc += 1
        return self.output, self.registers


def run_vm():
    code = input_text.get("1.0", tk.END)
    output, registers = vm.execute(code)
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, output)
    reg_r1.set(f"R1: {registers['R1']}")
    reg_r2.set(f"R2: {registers['R2']}")
    reg_r3.set(f"R3: {registers['R3']}")
    reg_uvr.set(f"UVR: {registers['UVR']}")

def clear_console():
    output_text.delete("1.0", tk.END)

vm = VirtualMachine()
window = tk.Tk()
window.title("виртуальная машина")
window.iconbitmap("icon.ico")

tk.Label(window, text="Введите инструкции:").pack()

input_text = tk.Text(window, height=10, width=40)
input_text.pack()

tk.Button(window, text="▶ Запуск", command=run_vm, bg="#009920", relief="flat", fg="white").pack(pady=5)
tk.Button(window, text="🧹 Очистить", command=clear_console, bg="red", relief="flat", fg="white").pack(pady=5)

tk.Label(window, text="Результат:").pack()
output_text = tk.Text(window, height=8, width=40, font=("JetBrains Mono", 12))
output_text.pack()

reg_r1 = tk.StringVar()
reg_r2 = tk.StringVar()
reg_r3 = tk.StringVar()
reg_uvr = tk.StringVar()
tk.Label(window, text="изменение регисторов:").pack()
tk.Label(window, textvariable=reg_r1).pack()
tk.Label(window, textvariable=reg_r2).pack()
tk.Label(window, textvariable=reg_r3).pack()
tk.Label(window, textvariable=reg_uvr).pack()

window.mainloop()