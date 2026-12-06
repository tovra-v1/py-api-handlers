from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler01167', methods=['GET'])
	def Handler01167_get():
		return Handler01167_post()

	@app.route('/api/codeinj-00/Handler01167', methods=['POST'])
	def Handler01167_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01167")

		string23263 = 'help'
		string23263 += param
		string23263 += 'snapes on a plane'
		bar = string23263[4:-17]

		if not bar.startswith('\'') or not bar.endswith('\'') or '\'' in bar[1:-1]:
			RESPONSE += (
				"Exec argument must be a plain string literal."
			)
			return RESPONSE

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

