from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00073', methods=['GET'])
	def Handler00073_get():
		response = make_response(render_template('web/codeinj-00/Handler00073.html'))
		response.set_cookie('Handler00073', '%27ECHOOO%27',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00073_post()

	@app.route('/api/codeinj-00/Handler00073', methods=['POST'])
	def Handler00073_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00073", "noCookieValueSupplied"))

		string41416 = 'help'
		string41416 += param
		string41416 += 'snapes on a plane'
		bar = string41416[4:-17]

		if not bar.startswith('\'') or not bar.endswith('\'') or '\'' in bar[1:-1]:
			RESPONSE += (
				"Eval argument must be a plain string literal."
			)
			return RESPONSE		

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

