from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00171', methods=['GET'])
	def Handler00171_get():
		return Handler00171_post()

	@app.route('/api/pathtraver-00/Handler00171', methods=['POST'])
	def Handler00171_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00171")
		param = ""
		if values:
			param = values[0]

		map13848 = {}
		map13848['keyA-13848'] = 'a-Value'
		map13848['keyB-13848'] = param
		map13848['keyC'] = 'another-Value'
		bar = map13848['keyB-13848']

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

