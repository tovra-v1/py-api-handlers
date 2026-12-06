from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler00655', methods=['GET'])
	def Handler00655_get():
		return Handler00655_post()

	@app.route('/api/redirect-00/Handler00655', methods=['POST'])
	def Handler00655_post():
		RESPONSE = ""

		import helpers.utils
		param = ""
		
		for name in request.headers.keys():
			if name.lower() in helpers.utils.commonHeaderNames:
				continue
		
			if request.headers.get_all(name):
				param = name
				break

		string43400 = 'help'
		string43400 += param
		string43400 += 'snapes on a plane'
		bar = string43400[4:-17]

		import flask

		return flask.redirect(bar)

		return RESPONSE

