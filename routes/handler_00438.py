from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00438', methods=['GET'])
	def Handler00438_get():
		return Handler00438_post()

	@app.route('/api/pathtraver-00/Handler00438', methods=['POST'])
	def Handler00438_post():
		RESPONSE = ""

		param = request.headers.get("Handler00438")
		if not param:
		    param = ""

		map69463 = {}
		map69463['keyA-69463'] = 'a-Value'
		map69463['keyB-69463'] = param
		map69463['keyC'] = 'another-Value'
		bar = map69463['keyB-69463']

		import platform
		import codecs
		import helpers.utils
		from urllib.parse import urlparse
		from urllib.request import url2pathname

		startURIslashes = ""

		if platform.system() == "Windows":
			startURIslashes = "/"
		else:
			startURIslashes = "//"

		try:
			fileURI = urlparse("file:" + startURIslashes + helpers.utils.TESTFILES_DIR.replace('\\', '/').replace(' ', '_') + bar)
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
		except IOError:
			pass

		return RESPONSE

