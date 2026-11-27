/** Prefix an internal path with the site base. url('learn/x/') -> /base/learn/x/ */
export function url(path = ''): string {
  const b = import.meta.env.BASE_URL || '/';
  const base = b.endsWith('/') ? b : b + '/';
  return base + path.replace(/^\/+/, '');
}
export const lessonUrl = (id: string) => url(`learn/${id}/`);
