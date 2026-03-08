from padislib._api import padisapi
from padislib.api.decorators import group, title, hints, score

api = padisapi()


# PARTE A: Ajustes en Formulario HTML


@group(api, "Parte A: Ajustes en Formulario HTML 📐")
@title(api, "Campo 'Nombre de usuario' es requerido")
def check_name_is_required():
    api.html_checks.tag_is_required("index.html", "username")


@group(api, "Parte A: Ajustes en Formulario HTML 📐")
@title(api, "Existe campo 'Color del perfil' con una etiqueta asociada")
def check_color_select_exists():
    api.html_checks.has_specific_html5_tag(
        "index.html", "input", {"id": "profile-color"}
    )
    api.html_checks.has_specific_html5_tag(
        "index.html", "label", {"for": "profile-color"}
    )


@group(api, "Parte A: Ajustes en Formulario HTML 📐")
@title(api, "Campo 'Color del perfil' tiene un tipo adecuado")
def check_color_select_type():
    api.html_checks.has_specific_html5_tag(
        "index.html", "input", {"id": "profile-color", "type": "color"}
    )


@group(api, "Parte A: Ajustes en Formulario HTML 📐")
@title(api, "Existe el issue 'Parte A'")
def check_part_a_issue():
    api.version_control_checks.check_issue_exists("Parte A")


# PARTE B: Bootstrap


@group(api, "Parte B: Bootstrap 🖼️​")
@title(api, "Botón de envío con clase primaria")
def check_btn_primary():
    api.html_checks.has_specific_html5_tag(
        "index.html", "button", {"class": ["btn", "btn-primary"]}
    )


@group(api, "Parte B: Bootstrap 🖼️​")
@title(api, "Inputs con clase form-control y labels con form-label")
@hints(
    api,
    [
        [
            "Verifica que todos los inputs (excepto selector de color) tengan form-control y todas las labels tengan form-label",
            0,
        ],
    ],
)
def check_form_control_labels():
    api.html_checks.has_specific_html5_tag(
        "index.html",
        "input",
        [
            {"id": "username", "class": "form-control"},
            {"id": "interests", "class": "form-control"},
        ],
    )
    api.html_checks.has_specific_html5_tag(
        "index.html",
        "input",
        {"id": "profile-color"},
        exclude_args={"class": "form-control"},
    )
    api.html_checks.has_specific_html5_tag(
        "index.html",
        "label",
        {"class": "form-label"},
        count=3,
    )


@group(api, "Parte B: Bootstrap 🖼️​")
@title(api, "Existe el issue 'Parte B'")
def check_part_b_issue():
    api.version_control_checks.check_issue_exists("Parte B")


# PARTE C: Accesibilidad


@group(api, "Parte C: Evaluación y mejora de la accesibilidad 🔍​")
@title(api, "Labels correctamente creadas y asociadas")
def check_labels():
    api.accessibility_checks.check_form_labels("index.html")


@group(api, "Parte C: Evaluación y mejora de la accesibilidad 🔍​")
@title(api, "Título colocado correctamente")
def check_title():
    api.accessibility_checks.check_document_title("index.html")


@group(api, "Parte C: Evaluación y mejora de la accesibilidad 🔍​")
@title(api, "Idioma colocado correctamente")
def check_language():
    api.html_checks.has_specific_html5_tag("index.html", "html", {"lang": "es"})


@group(api, "Parte C: Evaluación y mejora de la accesibilidad 🔍​")
@title(api, "Headings existentes y ordenados correctamente")
def check_heading_order():
    api.accessibility_checks.check_heading_order("index.html")


@group(api, "Parte C: Evaluación y mejora de la accesibilidad 🔍​")
@title(api, "Corrección del contraste")
def check_contrast():
    api.accessibility_checks.check_color_contrast("index.html")


@group(api, "Parte C: Evaluación y mejora de la accesibilidad 🔍​")
@title(api, "Existe el issue 'Parte C'")
def check_part_c_issue():
    api.version_control_checks.check_issue_exists("Parte C")


api.end()