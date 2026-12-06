from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00402', methods=['GET'])
	def Handler00402_get():
		return Handler00402_post()

	@app.route('/api/weakrand-01/Handler00402', methods=['POST'])
	def Handler00402_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00402" in request.form.getlist(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf26982 = configparser.ConfigParser()
		conf26982.add_section('section26982')
		conf26982.set('section26982', 'keyA-26982', 'a_Value')
		conf26982.set('section26982', 'keyB-26982', param)
		bar = conf26982.get('section26982', 'keyA-26982')

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00402'[13:]
		user = f'SafeBarbara{num}'
		cookie = f'rememberMe{num}'
		value = str(base64.b64encode(random.SystemRandom().randbytes(32)))

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie: '
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

