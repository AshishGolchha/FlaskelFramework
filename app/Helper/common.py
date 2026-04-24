from flask import render_template, redirect, url_for, request

# -----------------------------
#  VIEW HELPER
# -----------------------------
def flaskel_view(template_name, **kwargs):
    return render_template(template_name, **kwargs)

# -----------------------------
#  REDIRECT HELPER
# -----------------------------
def flaskel_redirect(endpoint, **values):
    return redirect(url_for(endpoint, **values))

# -----------------------------
#  BACK HELPER
# -----------------------------
def flaskel_back(default_endpoint="dashboard"):
    referrer = request.referrer

    if referrer:
        return redirect(referrer)

    return redirect(url_for(default_endpoint))
