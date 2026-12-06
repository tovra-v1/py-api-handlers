from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00531', methods=['GET'])
	def Handler00531_get():
		return Handler00531_post()

	@app.route('/api/xss-00/Handler00531', methods=['POST'])
	def Handler00531_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Referer")
		
		if headers:
			param = headers[0]

		import configparser
		
		bar = 'safe!'
		conf18258 = configparser.ConfigParser()
		conf18258.add_section('section18258')
		conf18258.set('section18258', 'keyA-18258', 'a-Value')
		conf18258.set('section18258', 'keyB-18258', param)
		bar = conf18258.get('section18258', 'keyB-18258')


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

