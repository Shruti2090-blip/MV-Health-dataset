import tkinter as tk
from tkinter import filedialog, messagebox

# Main window
root = tk.Tk()
root.title("Health Dataset Analysis (Pure Python)")
root.geometry("600x500")

dataset = []  # Global variable to store CSV data
headers = []

# --- Functions ---
def load_dataset():
    global dataset, headers
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if file_path:
        try:
            with open(file_path, 'r') as file:
                dataset = []
                lines = file.readlines()
                headers = lines[0].strip().split(',')
                for line in lines[1:]:
                    row = line.strip().split(',')
                    # Convert numeric values to float, leave others as string
                    row = [float(x) if x.replace('.','',1).isdigit() else x for x in row]
                    dataset.append(row)
            messagebox.showinfo("Success", "Dataset loaded successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load dataset: {e}")

def show_statistics():
    if not dataset:
        messagebox.showwarning("Warning", "Please load a dataset first.")
        return
    
    stats_window = tk.Toplevel(root)
    stats_window.title("Descriptive Statistics")
    
    text = tk.Text(stats_window, width=80, height=25)
    text.pack()
    
    text.insert(tk.END, f"{'Column':<20}{'Min':<10}{'Max':<10}{'Mean':<10}\n")
    text.insert(tk.END, "-"*60 + "\n")
    
    for col in range(len(headers)):
        values = []
        for row in dataset:
            if isinstance(row[col], (int,float)):
                values.append(row[col])
        if values:
            col_min = min(values)
            col_max = max(values)
            col_mean = sum(values)/len(values)
            text.insert(tk.END, f"{headers[col]:<20}{col_min:<10.2f}{col_max:<10.2f}{col_mean:<10.2f}\n")

def show_correlation():
    if not dataset:
        messagebox.showwarning("Warning", "Please load a dataset first.")
        return
    
    corr_window = tk.Toplevel(root)
    corr_window.title("Correlation Matrix")
    
    text = tk.Text(corr_window, width=100, height=25)
    text.pack()
    
    # Numeric columns only
    numeric_cols = []
    for col in range(len(headers)):
        if all(isinstance(row[col], (int,float)) for row in dataset):
            numeric_cols.append(col)
    
    # Header row
    text.insert(tk.END, f"{'':<15}")
    for col in numeric_cols:
        text.insert(tk.END, f"{headers[col]:<15}")
    text.insert(tk.END, "\n" + "-"*15*len(numeric_cols) + "\n")
    
    # Compute correlations
    for i in numeric_cols:
        text.insert(tk.END, f"{headers[i]:<15}")
        col_i = [row[i] for row in dataset]
        mean_i = sum(col_i)/len(col_i)
        std_i = (sum((x-mean_i)**2 for x in col_i)/len(col_i))**0.5
        for j in numeric_cols:
            col_j = [row[j] for row in dataset]
            mean_j = sum(col_j)/len(col_j)
            std_j = (sum((x-mean_j)**2 for x in col_j)/len(col_j))**0.5
            cov = sum((col_i[k]-mean_i)*(col_j[k]-mean_j) for k in range(len(col_i)))/len(col_i)
            corr = cov / (std_i*std_j) if std_i*std_j != 0 else 0
            text.insert(tk.END, f"{corr:<15.2f}")
        text.insert(tk.END, "\n")

# --- Buttons ---
tk.Button(root, text="Load Dataset", width=40, command=load_dataset).pack(pady=10)
tk.Button(root, text="Show Descriptive Statistics", width=40, command=show_statistics).pack(pady=10)
tk.Button(root, text="Show Correlation Matrix", width=40, command=show_correlation).pack(pady=10)
tk.Button(root, text="Exit", width=40, command=root.quit).pack(pady=10)

root.mainloop()
