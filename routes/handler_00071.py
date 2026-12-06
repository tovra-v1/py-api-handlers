from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00071', methods=['GET'])
	def Handler00071_get():
		response = make_response(render_template('web/trustbound-00/Handler00071.html'))
		response.set_cookie('Handler00071', 'my-user-id',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00071_post()

	@app.route('/api/trustbound-00/Handler00071', methods=['POST'])
	def Handler00071_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00071", "noCookieValueSupplied"))

		string39223 = ''
		data12 = ''
		copy = string39223
		string39223 = ''
		string39223 += param
		copy += 'SomeOKString'
		bar = copy

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

