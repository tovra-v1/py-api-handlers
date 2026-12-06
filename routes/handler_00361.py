from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00361', methods=['GET'])
	def Handler00361_get():
		return Handler00361_post()

	@app.route('/api/pathtraver-00/Handler00361', methods=['POST'])
	def Handler00361_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00361" in request.form.getlist(name):
				param = name
				break

		map27963 = {}
		map27963['keyA-27963'] = 'a-Value'
		map27963['keyB-27963'] = param
		map27963['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map27963['keyB-27963']
		bar = map27963['keyA-27963']

		import pathlib
		import helpers.utils

		try:
			static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
			p = static_files / bar
			RESPONSE += (
				f'The beginning of file: \'{escape_for_html(str(p))}\' is:\n\n'
				f'{escape_for_html(p.read_text()[:1000])}'
			)
		except OSError:
			RESPONSE += (
				f'Problem reading from file \'{{escape_for_html(fileName)}}\': '
				f'{escape_for_html(e.strerror)}'
			)

		return RESPONSE

