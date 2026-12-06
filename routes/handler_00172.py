from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00172', methods=['GET'])
	def Handler00172_get():
		return Handler00172_post()

	@app.route('/api/pathtraver-00/Handler00172', methods=['POST'])
	def Handler00172_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00172")
		param = ""
		if values:
			param = values[0]

		string13080 = 'help'
		string13080 += param
		string13080 += 'snapes on a plane'
		bar = string13080[4:-17]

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

