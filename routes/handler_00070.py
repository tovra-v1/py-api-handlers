from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00070', methods=['GET'])
	def Handler00070_get():
		response = make_response(render_template('web/trustbound-00/Handler00070.html'))
		response.set_cookie('Handler00070', 'my-user-id',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00070_post()

	@app.route('/api/trustbound-00/Handler00070', methods=['POST'])
	def Handler00070_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00070", "noCookieValueSupplied"))

		import configparser
		
		bar = 'safe!'
		conf61831 = configparser.ConfigParser()
		conf61831.add_section('section61831')
		conf61831.set('section61831', 'keyA-61831', 'a_Value')
		conf61831.set('section61831', 'keyB-61831', param)
		bar = conf61831.get('section61831', 'keyA-61831')

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

