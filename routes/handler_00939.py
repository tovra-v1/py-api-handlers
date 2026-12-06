from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00939', methods=['GET'])
	def Handler00939_get():
		return Handler00939_post()

	@app.route('/api/xpathi-01/Handler00939', methods=['POST'])
	def Handler00939_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00939" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00939"}\'."
		param = query_string[paramLoc + len("Handler00939") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map93063 = {}
		map93063['keyA-93063'] = 'a-Value'
		map93063['keyB-93063'] = param
		map93063['keyC'] = 'another-Value'
		bar = map93063['keyB-93063']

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

