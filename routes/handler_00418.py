from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00418', methods=['GET'])
	def Handler00418_get():
		return Handler00418_post()

	@app.route('/api/redirect-00/Handler00418', methods=['POST'])
	def Handler00418_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00418" in request.form.getlist(name):
				param = name
				break

		TestParam = "This should never happen"
		if 'should' not in TestParam:
			bar = "Ifnot case passed"
		else:
			bar = param

		import flask

		return flask.redirect(bar)

		return RESPONSE

