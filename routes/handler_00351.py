from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00351', methods=['GET'])
	def Handler00351_get():
		return Handler00351_post()

	@app.route('/api/pathtraver-00/Handler00351', methods=['POST'])
	def Handler00351_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00351" in request.form.getlist(name):
				param = name
				break

		bar = param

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

