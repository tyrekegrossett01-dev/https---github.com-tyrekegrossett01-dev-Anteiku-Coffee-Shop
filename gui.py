# =========================================
# DASHBOARD
# Owner: Tyreke (Phase 1 and 3)
# =========================================

def logout_clicked(main_window):
    """Log out and return to the login screen."""
    accounts.log_out()
    main_window.destroy()
    open_login_window()


def open_main_window():
    """Display the main dashboard after successful login."""
    main_window = tk.Tk()
    main_window.title("Anteiku Coffee Shop Management System")
    main_window.geometry("400x460")
    main_window.resizable(False, False)

    tk.Label(
        main_window,
        text="ANTEIKU COFFEE SHOP",
        font=("Helvetica", 18, "bold")
    ).pack(pady=(20, 5))

    tk.Label(
        main_window,
        text=f"Logged in as: {storage.current_user['username']}"
    ).pack(pady=(0, 20))

    tk.Button(
        main_window,
        text="Take Order / Payments",
        width=28,
        height=2,
        command=open_order_window
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Menu Management",
        width=28,
        height=2,
        command=open_menu_window
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Inventory Management",
        width=28,
        height=2,
        command=open_inventory_window
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Sales Reports",
        width=28,
        height=2,
        command=open_report_window
    ).pack(pady=5)

    tk.Button(
        main_window,
        text="Log Out",
        width=28,
        command=lambda: logout_clicked(main_window)
    ).pack(pady=(15, 5))

    tk.Button(
        main_window,
        text="Exit",
        width=28,
        command=main_window.destroy
    ).pack(pady=5)

    main_window.mainloop()