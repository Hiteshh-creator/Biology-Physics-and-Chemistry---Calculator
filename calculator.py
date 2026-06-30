# Biology Physics Chemistry Calculator
# Built by Hitesh | Class 11 PCMB | June 2026

def show_menu():
    print("\n" + "="*44)
    print("   BIOPHYCHEM — PCMB Study Calculator")
    print("="*44)
    print("1. Unit Converter")
    print("2. Chemistry Calculator")
    print("3. Physics Calculator")
    print("4. Biology Tools")
    print("5. Exit")
    print("="*44)

# ── MODULE 1: UNIT CONVERTER ──────────────────
def unit_converter():
    print("\n── Unit Converter ──")
    print("1. Temperature")
    print("2. Mass")
    print("3. Distance")
    print("4. Energy")
    choice = input("Choose: ")

    if choice == "1":
        print("1. Celsius to Fahrenheit")
        print("2. Celsius to Kelvin")
        print("3. Fahrenheit to Celsius")
        c = input("Choose: ")
        val = float(input("Enter value: "))
        if c == "1":
            print(f"Result: {(val * 9/5) + 32:.2f} °F")
        elif c == "2":
            print(f"Result: {val + 273.15:.2f} K")
        elif c == "3":
            print(f"Result: {(val - 32) * 5/9:.2f} °C")

    elif choice == "2":
        print("1. Grams to Kilograms")
        print("2. Kilograms to Grams")
        print("3. Grams to Milligrams")
        c = input("Choose: ")
        val = float(input("Enter value: "))
        if c == "1":
            print(f"Result: {val / 1000:.4f} kg")
        elif c == "2":
            print(f"Result: {val * 1000:.2f} g")
        elif c == "3":
            print(f"Result: {val * 1000:.2f} mg")

    elif choice == "3":
        print("1. Metres to Centimetres")
        print("2. Kilometres to Metres")
        print("3. Centimetres to Metres")
        c = input("Choose: ")
        val = float(input("Enter value: "))
        if c == "1":
            print(f"Result: {val * 100:.2f} cm")
        elif c == "2":
            print(f"Result: {val * 1000:.2f} m")
        elif c == "3":
            print(f"Result: {val / 100:.4f} m")

    elif choice == "4":
        print("1. Joules to Calories")
        print("2. Calories to Joules")
        c = input("Choose: ")
        val = float(input("Enter value: "))
        if c == "1":
            print(f"Result: {val / 4.184:.4f} cal")
        elif c == "2":
            print(f"Result: {val * 4.184:.4f} J")

# ── MODULE 2: CHEMISTRY ───────────────────────
def chemistry_calculator():
    print("\n── Chemistry Calculator ──")
    print("1. Moles to Grams")
    print("2. Grams to Moles")
    print("3. Molarity")
    print("4. pH Calculator")
    print("5. Percentage Composition")
    choice = input("Choose: ")

    if choice == "1":
        moles = float(input("Enter moles: "))
        molar_mass = float(input("Enter molar mass (g/mol): "))
        print(f"Result: {moles * molar_mass:.4f} grams")

    elif choice == "2":
        grams = float(input("Enter grams: "))
        molar_mass = float(input("Enter molar mass (g/mol): "))
        print(f"Result: {grams / molar_mass:.4f} moles")

    elif choice == "3":
        moles = float(input("Enter moles of solute: "))
        volume = float(input("Enter volume of solution (litres): "))
        print(f"Molarity: {moles / volume:.4f} mol/L")

    elif choice == "4":
        import math
        h_conc = float(input("Enter [H⁺] concentration (mol/L): "))
        print(f"pH: {-math.log10(h_conc):.4f}")

    elif choice == "5":
        element_mass = float(input("Enter mass of element: "))
        total_mass = float(input("Enter total molar mass of compound: "))
        print(f"Percentage: {(element_mass / total_mass) * 100:.2f}%")

# ── MODULE 3: PHYSICS ─────────────────────────
def physics_calculator():
    print("\n── Physics Calculator ──")
    print("1. Force  (F = ma)")
    print("2. Velocity  (v = u + at)")
    print("3. Kinetic Energy  (KE = ½mv²)")
    print("4. Ohm's Law  (V = IR)")
    print("5. Wave Speed  (v = fλ)")
    choice = input("Choose: ")

    if choice == "1":
        m = float(input("Mass (kg): "))
        a = float(input("Acceleration (m/s²): "))
        print(f"Force: {m * a:.4f} N")

    elif choice == "2":
        u = float(input("Initial velocity (m/s): "))
        a = float(input("Acceleration (m/s²): "))
        t = float(input("Time (s): "))
        print(f"Final velocity: {u + a * t:.4f} m/s")

    elif choice == "3":
        m = float(input("Mass (kg): "))
        v = float(input("Velocity (m/s): "))
        print(f"Kinetic Energy: {0.5 * m * v**2:.4f} J")

    elif choice == "4":
        print("1. Find Voltage")
        print("2. Find Current")
        print("3. Find Resistance")
        c = input("Choose: ")
        if c == "1":
            I = float(input("Current (A): "))
            R = float(input("Resistance (Ω): "))
            print(f"Voltage: {I * R:.4f} V")
        elif c == "2":
            V = float(input("Voltage (V): "))
            R = float(input("Resistance (Ω): "))
            print(f"Current: {V / R:.4f} A")
        elif c == "3":
            V = float(input("Voltage (V): "))
            I = float(input("Current (A): "))
            print(f"Resistance: {V / I:.4f} Ω")

    elif choice == "5":
        f = float(input("Frequency (Hz): "))
        wavelength = float(input("Wavelength (m): "))
        print(f"Wave speed: {f * wavelength:.4f} m/s")

# ── MODULE 4: BIOLOGY ─────────────────────────
def biology_tools():
    print("\n── Biology Tools ──")
    print("1. BMI Calculator")
    print("2. Microscope Magnification")
    print("3. Cardiac Output")
    choice = input("Choose: ")

    if choice == "1":
        weight = float(input("Weight (kg): "))
        height = float(input("Height (m): "))
        bmi = weight / (height ** 2)
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"
        print(f"BMI: {bmi:.2f} — {category}")

    elif choice == "2":
        image_size = float(input("Image size (mm): "))
        actual_size = float(input("Actual size (mm): "))
        print(f"Magnification: x{image_size / actual_size:.2f}")

    elif choice == "3":
        heart_rate = float(input("Heart rate (beats/min): "))
        stroke_volume = float(input("Stroke volume (mL): "))
        print(f"Cardiac Output: {heart_rate * stroke_volume:.2f} mL/min")
        print(f"               ({(heart_rate * stroke_volume)/1000:.2f} L/min)")

# ── MAIN LOOP ─────────────────────────────────
def main():
    print("\nWelcome to BioPhyChem Calculator!")
    print("Your PCMB study companion.")

    while True:
        show_menu()
        choice = input("\nChoose a tool (1-5): ")

        if choice == "1":
            unit_converter()
        elif choice == "2":
            chemistry_calculator()
        elif choice == "3":
            physics_calculator()
        elif choice == "4":
            biology_tools()
        elif choice == "5":
            print("\nGood luck studying. See you tomorrow.\n")
            break
        else:
            print("Invalid choice. Try again.")

main()
