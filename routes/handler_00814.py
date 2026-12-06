from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00814', methods=['GET'])
	def Handler00814_get():
		return Handler00814_post()

	@app.route('/api/redirect-00/Handler00814', methods=['POST'])
	def Handler00814_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00814")
		param = ""
		if values:
			param = values[0]

		string23114 = 'help'
		string23114 += param
		string23114 += 'snapes on a plane'
		bar = string23114[4:-17]

		import flask

		return flask.redirect(bar)

		return RESPONSE

