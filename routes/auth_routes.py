from flask import Blueprint, render_template, request, redirect, url_for, flash, session
import core.auth as auth
from core.persistence import get_negocio_by_id

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/")
def index():
    """Muestra la página de inicio (landing pública SaaS de Turnify)."""
    return render_template("auth/landing_saas.html")

@auth_bp.route("/admin/login", methods=["GET", "POST"])
def login_admin_view():
    """Muestra el login de administrador y delega la validación a core/auth.py."""
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")
        ok, msg = auth.login_admin(email, password)
        if ok:
            return redirect(url_for("admin.dashboard"))
        flash(msg, "danger")
    return render_template("auth/login_admin.html")

@auth_bp.route("/registro", methods=["GET", "POST"])
def registro_negocio_view():
    """Formulario público para dar de alta un nuevo comercio SaaS (multi-tenant)."""
    if request.method == "POST":
        nombre = request.form.get("nombre")
        url_id = request.form.get("url_id")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        
        if password != confirm_password:
            flash("Las contraseñas no coinciden.", "danger")
            return render_template("auth/registro_negocio.html")
            
        ok, msg = auth.registrar_negocio(nombre, url_id, email, password)
        if ok:
            flash("Negocio registrado exitosamente. Ahora podés iniciar sesión.", "success")
            return redirect(url_for("auth.login_admin_view"))
        flash(msg, "danger")
    return render_template("auth/registro_negocio.html")

@auth_bp.route("/terminos")
def terminos_view():
    return render_template("legal/terminos.html")

@auth_bp.route("/privacidad")
def privacidad_view():
    return render_template("legal/privacidad.html")

@auth_bp.route("/logout")
def logout():
    """Cierra la sesión activa del administrador y redirige al inicio."""
    auth.logout()
    return redirect("/")
