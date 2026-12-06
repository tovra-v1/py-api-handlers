from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00940', methods=['GET'])
	def Handler00940_get():
		return Handler00940_post()

	@app.route('/api/xpathi-01/Handler00940', methods=['POST'])
	def Handler00940_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00940" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00940"}\'."
		param = query_string[paramLoc + len("Handler00940") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map33295 = {}
		map33295['keyA-33295'] = 'a-Value'
		map33295['keyB-33295'] = param
		map33295['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map33295['keyB-33295']
		bar = map33295['keyA-33295']

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=$name]'
			nodes = root.xpath(query, name=bar)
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

