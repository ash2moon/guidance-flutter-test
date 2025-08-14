
import guidance
from guidance import select, gen
from guidance.library import one_or_more, optional
from model import lm

# Stateless functions for Flutter code generation grammar
@guidance(stateless=True)
def _gen_text(lm):
    """Generates a string literal."""
    return lm + "'" + gen(regex="[a-zA-Z ]+") + "'"

@guidance(stateless=True)
def _gen_widget(lm):
    """Selects and generates a Flutter widget."""
    return lm + select([_gen_text_widget(), _gen_container_widget(), _gen_column_widget()])

@guidance(stateless=True)
def _gen_text_widget(lm):
    """Generates a Text widget."""
    lm += "Text("
    lm += _gen_text()
    lm += ")"
    return lm

@guidance(stateless=True)
def _gen_container_widget(lm):
    """Generates a Container widget with a child."""
    lm += "Container(\
"
    lm += "  child: "
    lm += _gen_widget()
    lm += ",\n)"
    return lm

@guidance(stateless=True)
def _gen_column_widget(lm):
    """Generates a Column widget with multiple children."""
    lm += "Column(\
"
    lm += "  children: [\n"
    lm += one_or_more(select([_gen_text_widget(), _gen_container_widget()]))
    lm += "  ],\n)"
    return lm

@guidance(stateless=True)
def _gen_scaffold(lm):
    """Generates a Scaffold widget for the app's basic layout."""
    lm += "Scaffold(\
"
    lm += "  appBar: AppBar(\
"
    lm += "    title: Text('Generated App'),\n"
    lm += "  ),\n"
    lm += "  body: "
    lm += _gen_widget()
    lm += ",\n)"
    return lm

@guidance(stateless=True)
def _gen_material_app(lm):
    """Generates the MaterialApp widget."""
    lm += "MaterialApp(\
"
    lm += "  home: "
    lm += _gen_scaffold()
    lm += ",\n)"
    return lm

@guidance(stateless=True)
def _gen_main_function(lm):
    """Generates the main function and the root widget."""
    lm += "import 'package:flutter/material.dart';\n\n"
    lm += "void main() {\n"
    lm += "  runApp(const MyApp());\n"
    lm += "}\n\n"
    lm += "class MyApp extends StatelessWidget {\n"
    lm += "  const MyApp({super.key});\n\n"
    lm += "  @override\n"
    lm += "  Widget build(BuildContext context) {\n"
    lm += "    return "
    lm += _gen_material_app()
    lm += ";\n"
    lm += "  }\n"
    lm += "}\n"
    return lm

@guidance
def make_flutter_app(lm):
    """Generates a complete simple Flutter application."""
    return lm + _gen_main_function()

# Generate the Flutter app
lm += make_flutter_app()

print(lm)
