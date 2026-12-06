from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00019', methods=['GET'])
	def Handler00019_get():
		response = make_response(render_template('web/xpathi-00/Handler00019.html'))
		response.set_cookie('Handler00019', '2222',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00019_post()

	@app.route('/api/xpathi-00/Handler00019', methods=['POST'])
	def Handler00019_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00019", "noCookieValueSupplied"))

		map31715 = {}
		map31715['keyA-31715'] = 'a-Value'
		map31715['keyB-31715'] = param
		map31715['keyC'] = 'another-Value'
		bar = map31715['keyB-31715']

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=\'{bar}\']'
			run_query = lxml.etree.XPath(query)
			nodes = run_query(root)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

