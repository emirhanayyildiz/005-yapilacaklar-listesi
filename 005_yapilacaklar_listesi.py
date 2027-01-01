def normalize_task(value: str) -> str | None:
    """Trim and validate a task label."""
    if not isinstance(value, str):
        return None
    task = value.strip()
    if not task:
        return None
    if len(task) > 200:
        raise ValueError("Görev en fazla 200 karakter olabilir.")
    return task


def run_app():
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.title("005 - Yapılacaklar Listesi")
    root.geometry("360x360")

    entry = tk.Entry(root, width=34)
    entry.pack(pady=8, padx=12)

    task_list = tk.Listbox(root, width=40, height=12)
    task_list.pack(pady=8, padx=12, fill=tk.BOTH, expand=True)

    def add_task():
        try:
            task = normalize_task(entry.get())
        except ValueError as exc:
            messagebox.showerror("Hata", str(exc))
            return
        if task is None:
            return
        task_list.insert(tk.END, task)
        entry.delete(0, tk.END)

    def delete_task():
        selection = task_list.curselection()
        if selection:
            task_list.delete(selection[0])

    controls = tk.Frame(root)
    controls.pack(fill=tk.X, padx=12, pady=8)
    tk.Button(controls, text="Ekle", command=add_task).pack(side=tk.LEFT)
    tk.Button(controls, text="Seçileni Sil", command=delete_task).pack(side=tk.RIGHT)
    entry.bind("<Return>", lambda _event: add_task())
    root.mainloop()


if __name__ == "__main__":
    run_app()
