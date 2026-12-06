from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler01094', methods=['GET'])
	def Handler01094_get():
		return Handler01094_post()

	@app.route('/api/trustbound-00/Handler01094', methods=['POST'])
	def Handler01094_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		superstring = f'36072{param}abcd'
		bar = superstring[len('36072'):len(superstring)-5]

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

