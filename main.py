import tkinter as tk
import math

class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Calculator")

        # Create the entry field
        self.entry = tk.Entry(master, width=35, justify='right', font=('Arial', 16))
        self.entry.grid(row=0, column=0, columnspan=5, padx=10, pady=10)
        
        # Memory variable
        self.memory = 0

        # Row 1 - Scientific Functions
        self.create_button("sin", 1, 0)
        self.create_button("cos", 1, 1)
        self.create_button("tan", 1, 2)
        self.create_button("√", 1, 3)
        self.create_button("^", 1, 4)
        
        # Row 2 - More Functions
        self.create_button("log", 2, 0)
        self.create_button("ln", 2, 1)
        self.create_button("π", 2, 2)
        self.create_button("e", 2, 3)
        self.create_button("(", 2, 4)
        
        # Row 3 - Numbers and Operators
        self.create_button("7", 3, 0)
        self.create_button("8", 3, 1)
        self.create_button("9", 3, 2)
        self.create_button("/", 3, 3)
        self.create_button(")", 3, 4)
        
        # Row 4 - Numbers and Operators
        self.create_button("4", 4, 0)
        self.create_button("5", 4, 1)
        self.create_button("6", 4, 2)
        self.create_button("*", 4, 3)
        self.create_button("M+", 4, 4)
        
        # Row 5 - Numbers and Operators
        self.create_button("1", 5, 0)
        self.create_button("2", 5, 1)
        self.create_button("3", 5, 2)
        self.create_button("-", 5, 3)
        self.create_button("M-", 5, 4)
        
        # Row 6 - Numbers and Operators
        self.create_button("0", 6, 0)
        self.create_button(".", 6, 1)
        self.create_button("=", 6, 2)
        self.create_button("+", 6, 3)
        self.create_button("MR", 6, 4)
        
        # Row 7 - Control Buttons
        self.create_button("C", 7, 0)
        self.create_button("CE", 7, 1)
        self.create_button("±", 7, 2)
        self.create_button("1/x", 7, 3)
        self.create_button("MC", 7, 4)
    def get_button_color(self, text):
        """Return background and text colors based on button type."""
        if text.isdigit() or text == '.':
            return '#E1F5FE', 'black'  # Light blue for numbers
        elif text in ['+', '-', '*', '/', '=']:
            return '#FFCDD2', '#D32F2F'  # Light red background, dark red text
        elif text in ['sin', 'cos', 'tan', 'log', 'ln']:
            return '#C8E6C9', '#2E7D32'  # Light green background, dark green text
        elif text in ['M+', 'M-', 'MR', 'MC']:
            return '#FFF9C4', '#F57F17'  # Light yellow background, dark yellow text
        elif text in ['√', '^', 'π', 'e', '1/x', '±']:
            return '#E1BEE7', '#6A1B9A'  # Light purple background, dark purple text
        elif text in ['C', 'CE']:
            return '#FFCCBC', '#D84315'  # Light orange background, dark orange text
        else:
            return '#F5F5F5', 'black'  # Light gray background, black text (for parentheses)

    def create_button(self, text, row, column):
        bg_color, fg_color = self.get_button_color(text)
        button = tk.Button(
            self.master, 
            text=text, 
            width=5, 
            height=2, 
            font=('Arial', 16), 
            bg=bg_color,
            fg=fg_color,
            activebackground='#BDBDBD',  # Slightly darker when clicked
            command=lambda t=text: self.button_click(t)
        )
        button.grid(row=row, column=column, padx=2, pady=2)
        return button
    
    def button_click(self, text):
        current = self.entry.get()
        
        if text == "=":
            try:
                # Replace special symbols with math functions
                expr = current.replace('^', '**').replace('√', 'math.sqrt').replace('π', 'math.pi')
                expr = expr.replace('e', 'math.e').replace('log', 'math.log10').replace('ln', 'math.log')
                expr = expr.replace('sin', 'math.sin').replace('cos', 'math.cos').replace('tan', 'math.tan')
                
                # Handle degree to radian conversion for trigonometric functions
                expr = expr.replace('math.sin(', 'math.sin(math.radians(')
                expr = expr.replace('math.cos(', 'math.cos(math.radians(')
                expr = expr.replace('math.tan(', 'math.tan(math.radians(')
                
                result = str(eval(expr, {"__builtins__": None}, {"math": math}))
                self.entry.delete(0, tk.END)
                self.entry.insert(0, result)
            except Exception as e:
                self.entry.delete(0, tk.END)
                self.entry.insert(0, "Error")
                
        elif text == "C":
            self.entry.delete(0, tk.END)
            
        elif text == "CE":
            self.entry.delete(0, tk.END)
            
        elif text == "±":
            if current and current[0] == '-':
                self.entry.delete(0)
            else:
                self.entry.insert(0, '-')
                
        elif text == "1/x":
            try:
                result = 1 / float(current)
                self.entry.delete(0, tk.END)
                self.entry.insert(0, str(result))
            except:
                self.entry.delete(0, tk.END)
                self.entry.insert(0, "Error")
                
        # Memory functions
        elif text == "M+":
            try:
                self.memory += float(current)
            except:
                pass
                
        elif text == "M-":
            try:
                self.memory -= float(current)
            except:
                pass
                
        elif text == "MR":
            self.entry.delete(0, tk.END)
            self.entry.insert(0, str(self.memory))
            
        elif text == "MC":
            self.memory = 0
            
        else:
            # For functions, add parentheses
            if text in ["sin", "cos", "tan", "log", "ln", "√"]:
                self.entry.insert(tk.END, text + "(")
            else:
                self.entry.insert(tk.END, text)

root = tk.Tk()
calculator = Calculator(root)
root.mainloop()