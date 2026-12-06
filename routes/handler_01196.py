from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-02/Handler01196', methods=['GET'])
	def Handler01196_get():
		return Handler01196_post()

	@app.route('/api/pathtraver-02/Handler01196', methods=['POST'])
	def Handler01196_post():
		RESPONSE = ""

		param = request.headers.get("Handler01196")
		if not param:
		    param = ""


		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{param}'
			with open(fileName, 'wb') as fd:
				RESPONSE += (
					f'Now ready to write to file: {escape_for_html(fileName)}'
				)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)

		return RESPONSE


