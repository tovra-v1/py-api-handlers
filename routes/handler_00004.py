from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00004', methods=['GET'])
	def Handler00004_get():
		response = make_response(render_template('web/pathtraver-00/Handler00004.html'))
		response.set_cookie('Handler00004', 'Filename',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00004_post()

	@app.route('/api/pathtraver-00/Handler00004', methods=['POST'])
	def Handler00004_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00004", "noCookieValueSupplied"))

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import codecs
		import helpers.utils

		try:
			fileTarget = codecs.open(f'{helpers.utils.TESTFILES_DIR}/{bar}','r','utf-8')

			RESPONSE += (
				f"Access to file: \'{escape_for_html(fileTarget.name)}\' created."
			)

			RESPONSE += (
				" And file already exists."
			)

		except FileNotFoundError:
			RESPONSE += (
				" But file doesn't exist yet."
			)

		return RESPONSE

